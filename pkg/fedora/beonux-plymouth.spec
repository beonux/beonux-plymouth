# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0

Name:           beonux-plymouth
Version:        0.0.1
Release:        1%{?dist}
Summary:        The start picture of Beonux for Plymouth, light and dark
License:        (MIT OR Apache-2.0) AND LicenseRef-beonux-All-Rights-Reserved
URL:            https://github.com/beonux/%{name}
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  make
Requires:       plymouth-plugin-script

%description
Two themes for Plymouth: Dusk and Porcelain. They show the start of the
computer and ask for the passphrase of an encrypted disk. Installing them
changes nothing until a person chooses one.

%prep
%autosetup

%build

%install
%make_install

%files
%{_datadir}/plymouth/themes/beonux/
%{_datadir}/plymouth/themes/beonux-porcelain/
%{_datadir}/licenses/%{name}/

%changelog
* Thu Dec 31 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com> - 0.0.1-1
- First version. It is not released yet.
