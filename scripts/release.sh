#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0

# Write the files of a release into dist/. It sends nothing anywhere: release.yml does that,
# and only for a signed tag.
#
#   scripts/release.sh source    the source, and the list of its files
#   scripts/release.sh sums      the checksums, and the Arch recipe with the right one
#   scripts/release.sh notes     prints the notes of the release, after sums
#   scripts/release.sh title     prints the title: name, version and the band of the series
#   scripts/release.sh twice     makes the source two times, and fails when they differ
#
# The same commit gives the same archive: names, owners and times in it are fixed.
set -euo pipefail

name=beonux-plymouth
cd "$(dirname "$0")/.."
version=$(python3 -I scripts/check_versions.py --print)
archive=dist/$name-$version.tar.gz
mkdir -p dist

case ${1:-} in
source)
    git archive --format=tar --prefix="$name-$version/" HEAD | gzip -n -9 > "$archive"
    python3 -I scripts/sbom.py --output "dist/$name-$version.spdx.json"
    python3 -I scripts/cyclonedx.py "$name" "$version" < "dist/$name-$version.spdx.json" > "dist/$name-$version.cdx.json"
    ;;
sums)
    sum=$(sha256sum "$archive" | cut -d' ' -f1)
    sed "s|^sha256sums=.*|sha256sums=('$sum')|" pkg/arch/PKGBUILD > dist/PKGBUILD
    (cd dist && rm -f SHA256SUMS && sha256sum -- * > SHA256SUMS && sha256sum --quiet -c SHA256SUMS)
    cat dist/SHA256SUMS
    ;;
title)
    # A minor or major version takes the next band; beonux-core's AGENTS.md has the rule.
    case $version in
    0.0.*) band=Prodigy ;;
    *) echo "release.sh: the series of $version has no band yet" >&2 && exit 1 ;;
    esac
    echo "$name $version ($band)"
    ;;
notes)
    # The four parts that the standard asks for. Only the changelog is written by hand.
    [ -f dist/SHA256SUMS ] || { echo "release.sh: no checksums yet, run sums first" >&2 && exit 1; }
    url=https://github.com/beonux/$name
    before=$(git tag --list 'v*' --sort=-v:refname | grep -vxF "v$version" | head -n 1 || true)
    range=commits/v$version
    [ -z "$before" ] || range=compare/$before...v$version
    # A tag has its day. A trial may come before the day is known.
    if [ "${GITHUB_REF_TYPE:-branch}" = tag ] && ! grep -qxE "## \[${version//./\\.}\] - [0-9]{4}-[0-9]{2}-[0-9]{2}" CHANGELOG.md; then
        echo "release.sh: the heading of $version in CHANGELOG.md has no day, such as 2026-12-31" >&2
        exit 1
    fi
    highlights=$(awk -v head="## [$version]" 'index($0, head) == 1 { on = 1; next } /^## / { on = 0 } on && /^\* \*\*[^*]+\*\*: ./' CHANGELOG.md)
    count=$(grep -c . <<< "$highlights" || true)
    [ "$count" -ge 2 ] && [ "$count" -le 4 ] ||
        { echo "release.sh: CHANGELOG.md has $count highlights for $version, and a release has 2 to 4" >&2 && exit 1; }
    printf '## Highlights ⭐️\n\n%s\n\n' "$highlights"
    printf "## What's Changed\n\n%s\n\n" "$(git log --no-merges --reverse --format="* %s by @%an in $url/commit/%H" ${before:+"$before"..}HEAD |
        sed 's/ by @[^@]*\[bot\] in / by @dependabot in /; s/ by @[^@]* [^@]* in https/ by @sebastienrousseau in https/')"
    printf '## Checksums\n\nSHA-256 of every asset attached to this release:\n\n```text\n%s\n```\n\n' "$(cat dist/SHA256SUMS)"
    printf '**Full Changelog**: %s\n' "$url/$range"
    ;;
twice)
    "$0" source
    first=$(sha256sum "$archive" "dist/$name-$version.spdx.json" "dist/$name-$version.cdx.json")
    "$0" source
    [ "$first" = "$(sha256sum "$archive" "dist/$name-$version.spdx.json" "dist/$name-$version.cdx.json")" ]
    echo "[release] The same commit gives the same files."
    ;;
*)
    echo "release.sh: source, sums, notes or twice" >&2
    exit 2
    ;;
esac
