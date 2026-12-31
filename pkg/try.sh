#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0

# Build the package of one distribution, install it, use it and take it away again. It changes
# the system it runs on, so it runs only in a container that is thrown away:
#
#   scripts/release.sh source && scripts/release.sh sums
#   docker run --rm -e DISPOSABLE=1 -v "$PWD:/repo:ro" debian:trixie-slim /repo/pkg/try.sh debian
set -euo pipefail

name=beonux-plymouth
fail() { echo "try.sh: $*" >&2 && exit 1; }
[ "${DISPOSABLE:-}" = 1 ] || fail "this installs a package. Run it in a container, with DISPOSABLE=1"
archive=$(echo /repo/dist/"$name"-*.tar.gz)
[ -f "$archive" ] || fail "no source: run scripts/release.sh source"
version=$(basename "$archive" .tar.gz) version=${version#"$name-"}
work=$(mktemp -d)

# What `make install` writes is what a package has to bring, no more and no less.
wanted() {
    tar -xf "$archive" -C "$work"
    make --no-print-directory -C "$work/$name-$version" install DESTDIR="$work/wanted"
    (cd "$work/wanted" && find . -type f | sort)
}

debian() {
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq --no-install-recommends build-essential > /dev/null
    wanted > "$work/files"
    cp -r /repo/pkg/debian "$work/$name-$version/debian"
    (cd "$work/$name-$version" && dpkg-buildpackage -b -us -uc -nc)
    apt-get install -y -qq --no-install-recommends "$work/${name}_$version-1_all.deb" > /dev/null
    listed() { dpkg -L "$name"; }
    remove() { apt-get remove -y -qq "$name" > /dev/null; }
}

fedora() {
    dnf install -y -q rpm-build make tar gzip findutils diffutils > /dev/null
    wanted > "$work/files"
    mkdir -p "$work/rpm/SOURCES"
    cp "$archive" "$work/rpm/SOURCES/"
    rpmbuild -bb --define "_topdir $work/rpm" "/repo/pkg/fedora/$name.spec"
    dnf install -y -q "$work/rpm/RPMS/noarch/$name-$version"-*.rpm > /dev/null
    listed() { rpm -ql "$name"; }
    remove() { rpm -e "$name"; }
}

arch() {
    pacman -Syu --noconfirm --noprogressbar --needed base-devel > /dev/null
    wanted > "$work/files"
    # makepkg takes the archive that lies beside the recipe, and compares its checksum.
    mkdir "$work/arch"
    cp "$archive" /repo/dist/PKGBUILD "$work/arch/"
    chown -R nobody "$work/arch"
    chmod 755 "$work"
    (cd "$work/arch" && runuser -u nobody -- env HOME="$work/arch" makepkg --nodeps --noconfirm)
    pacman -U --noconfirm --noprogressbar "$work/arch/$name-$version"-*.pkg.tar.*
    listed() { pacman -Qlq "$name"; }
    remove() { pacman -R --noconfirm "$name" > /dev/null; }
}

# Plymouth can read them: its script plugin is there, and it knows both themes.
works() {
    [ -n "$(find /usr/lib* -path '*plymouth/script.so')" ] || fail "Plymouth has no script plugin here"
    themes=$(plymouth-set-default-theme --list)
    for theme in beonux beonux-porcelain; do
        grep -qx "$theme" <<< "$themes" || fail "Plymouth does not list $theme, only: $themes"
    done
}

case ${1:-} in
debian | fedora | arch) "$1" ;;
*) fail "debian, fedora or arch" ;;
esac
while read -r file; do
    cmp "$work/wanted/$file" "/$file" || fail "the package lacks $file, or has another"
done < "$work/files"
# Folders end with a slash or are folders; what Debian adds lies in share/doc.
extra=$(listed | while read -r file; do [ -d "$file" ] || echo ".$file"; done | sort | grep -v '^./usr/share/doc/' |
    comm -13 "$work/files" -)
[ -z "$extra" ] || fail "the package brings more: $extra"
works
remove
while read -r file; do [ ! -e "/$file" ] || fail "$file is still there"; done < "$work/files"
left=$(find /usr /etc /opt /boot /var/lib -iname '*beonux*' 2> /dev/null || true)
[ -z "$left" ] || fail "removing it left behind: $left"
echo "[try] $name $version: built, installed, used and removed on $1 with nothing left, $(wc -l < "$work/files") files."
