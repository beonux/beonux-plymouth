# Maintainer: Sebastien Rousseau <contact@beonux.com>
pkgname=beonux-plymouth
pkgver=0.0.1
pkgrel=1
pkgdesc='Apple-inspired minimal Plymouth boot animation for Beonux OS using the centered plain b mark'
arch=('any')
url='https://github.com/beonux/beonux-plymouth'
license=('MIT')
depends=('plymouth')
install=beonux-plymouth.install

package() {
    cd "$startdir"
    make install DESTDIR="$pkgdir"
}
