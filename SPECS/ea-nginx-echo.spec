Name:           ea-nginx-echo
Version:        0.66
# Doing release_prefix this way for Release allows for OBS-proof versioning, See EA-4552 for more details
%define release_prefix 4
Release:        %{release_prefix}%{?dist}.cpanel
Summary:        Echo provides various utilities that help testing and debugging of other modules.
License:        Custom, see LICENSE file.
Group:          System Environment/Libraries
URL:            http://www.cpanel.net
Vendor:         cPanel, Inc.
BuildRoot:      %{_tmppath}/%{name}-%{version}-%{release}-buildroot

BuildRequires:  ea-nginx-ngxdev
BuildRequires:  libxml2
BuildRequires:  libxml2-devel
BuildRequires:  libxslt-devel
Requires:       ea-nginx

Source0:        v%{version}.tar.gz
Source1:        ea-nginx-echo-module.conf

%description
This module wraps lots of Nginx internal APIs for streaming input and output, parallel/sequential subrequests, timers and sleeping, as well as various meta data accessing.

Basically it provides various utilities that help testing and debugging of other modules by trivially emulating different kinds of faked subrequest locations.

%prep
%setup -q -n echo-nginx-module-%{version}

%build
set -x

mypwd=`pwd`
# You will be in ./nginx-build after this source()
#    so that configure and make etc can happen.
# We probably want to popd back when we are done in there
. /opt/cpanel/ea-nginx-ngxdev/set_NGINX_CONFIGURE_array.sh
./auto/configure "${NGINX_CONFIGURE[@]}" --add-dynamic-module=$mypwd

make
popd

%install
set -x 

install -D %{SOURCE1} $RPM_BUILD_ROOT/etc/nginx/conf.d/modules/ea-nginx-echo-module.conf
install -D ./nginx-build/objs/ngx_http_echo_module.so $RPM_BUILD_ROOT%{_libdir}/nginx/modules/ngx_http_echo_module.so

%clean
rm -rf %{buildroot}

%files
%defattr(0644,root,root,0755)
/etc/nginx/conf.d/modules/ea-nginx-echo-module.conf
%attr(0755,root,root) %{_libdir}/nginx/modules/ngx_http_echo_module.so

%changelog
* Thu Dec 10 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.66-4
- EA-13699: Build against ea-nginx version v1.31.11

* Tue Nov 24 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.66-3
- EA-13676: Build against ea-nginx version v1.31.10

* Wed Nov 18 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.66-2
- EA-13664: Build against ea-nginx version v1.31.9

* Sat Oct 24 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.66-1
- EA-13621: Update ea-nginx-echo from v0.65 to v0.66

* Thu Oct 22 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.65-7
- EA-13617: Build against ea-nginx version v1.31.8

* Thu Oct 15 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.65-6
- EA-13600: Build against ea-nginx version v1.31.7

* Tue Sep 15 2026 Dan Muey <daniel.muey@webpros.com> - 0.65-5
- EA-13555: Build against ea-nginx version v1.31.6

* Thu Sep 03 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.65-4
- EA-13546: Build against ea-nginx version v1.31.5

* Tue Aug 25 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.65-3
- EA-13535: Build against ea-nginx version v1.31.4

* Thu Jul 16 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.65-2
- EA-13503: Build against ea-nginx version v1.31.3

* Sun Jun 21 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.65-1
- EA-13468: Update ea-nginx-echo from v0.64 to v0.65

* Wed Jun 17 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-10
- EA-13466: Rebuild against ea-nginx 1.31.2

* Fri May 22 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-9
- EA-13448: Build against ea-nginx version v1.31.1

* Wed May 13 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-8
- EA-13436: Build against ea-nginx version v1.31.0

* Thu Apr 16 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-7
- EA-13411: Build against ea-nginx version v1.30.0

* Wed Apr 08 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.64-6
- EA-13402: Build against ea-nginx version v1.29.8

* Tue Mar 31 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-5
- EA-13381: Build against ea-nginx version v1.29.7

* Tue Mar 10 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-4
- EA-13369: Build against ea-nginx version v1.29.6

* Wed Feb 04 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.64-3
- EA-13333: Build against ea-nginx version v1.29.5

* Tue Dec 09 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.64-2
- EA-13286: Build against ea-nginx version v1.29.4

* Fri Nov 14 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.64-1
- EA-13262: Update ea-nginx-echo from v0.63 to v0.64

* Tue Oct 28 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.63-12
- EA-13235: Build against ea-nginx version v1.29.3

* Wed Aug 13 2025 Dan Muey <daniel.muey@webpros.com> - 0.63-11
- EA-13069: Build against ea-nginx version v1.29.1

* Tue Feb 11 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.63-10
- EA-12703: Build against ea-nginx version v1.26.3

* Wed Aug 14 2024 Cory McIntire <cory@cpanel.net> - 0.63-9
- EA-12337: Build against ea-nginx version v1.26.2

* Mon Jun 10 2024 Cory McIntire <cory@cpanel.net> - 0.63-8
- EA-12203: Build against ea-nginx version v1.26.1

* Tue Apr 23 2024 Cory McIntire <cory@cpanel.net> - 0.63-7
- EA-12112: Build against ea-nginx version v1.26.0

* Tue Apr 16 2024 Cory McIntire <cory@cpanel.net> - 0.63-6
- EA-12100: Build against ea-nginx version v1.25.5

* Wed Feb 14 2024 Cory McIntire <cory@cpanel.net> - 0.63-5
- EA-11973: Build against ea-nginx version v1.25.4

* Thu Oct 26 2023 Cory McIntire <cory@cpanel.net> - 0.63-4
- EA-11772: Build against ea-nginx version v1.25.3

* Thu Aug 24 2023 Cory McIntire <cory@cpanel.net> - 0.63-3
- EA-11631: Build against ea-nginx version v1.25.2

* Thu Jun 15 2023 Cory McIntire <cory@cpanel.net> - 0.63-2
- EA-11496: Build against ea-nginx version v1.25.1

* Tue Apr 11 2023 Julian Brown <julian.brown@cpanel.net> - 0.63-1
- ZC-10483: Create ea-nginx-echo module

