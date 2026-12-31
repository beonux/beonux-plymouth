# Maintainer: Sebastien Rousseau <contact@beonux.com>
pkgname=beonux-plymouth
pkgver=0.0.1
pkgrel=1
pkgdesc='The start picture of Beonux for Plymouth, light and dark'
arch=('any')
url='https://github.com/beonux/beonux-plymouth'
license=('MIT')
depends=('plymouth')
install=beonux-plymouth.install

package() {
    cd "$startdir"
    make install DESTDIR="$pkgdir"
}
