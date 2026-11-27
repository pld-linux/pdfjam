Summary:	Utilities for join, rotate and align PDFs
Summary(pl.UTF-8):	Narzędzia do łączenia, rotacji i wyrównywania plików PDF
Name:		pdfjam
Version:	4.3.1
Release:	1
License:	GPL v2+
Group:		Applications/Printing
Source0:	https://github.com/pdfjam/pdfjam/releases/download/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	24114a605908c839e6abbfbaa4d1f876
URL:		https://github.com/pdfjam/pdfjam
Requires:	tetex-format-pdflatex
Requires:	tetex-latex
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Pdfjam assembles a list of documents (PDF, PS, EPS, JPG or PNG) into a
single PDF. It allows to rotate, scale, n-up, reorder and combine
pages freely using the pdfpages and graphicx packages for LaTeX. The
pdfnup, pdfjoin and pdf90 wrappers of earlier releases are no longer
provided upstream; use pdfjam options (--nup, --angle) instead.

%description -l pl.UTF-8
Pdfjam składa listę dokumentów (PDF, PS, EPS, JPG lub PNG) w
pojedynczy plik PDF. Pozwala obracać, skalować, umieszczać wiele stron
na jednej oraz dowolnie zmieniać kolejność i łączyć strony za pomocą
pakietów pdfpages i graphicx dla LaTeXa. Skrypty pdfnup, pdfjoin i
pdf90 z wcześniejszych wydań nie są już dostarczane przez upstream;
należy używać opcji pdfjam (--nup, --angle).

%prep
%setup -q

%install
rm -rf $RPM_BUILD_ROOT

install -d $RPM_BUILD_ROOT{%{_sysconfdir},%{_bindir},%{_mandir}/man1}
install -p pdfjam.conf $RPM_BUILD_ROOT%{_sysconfdir}
install -p bin/pdfjam $RPM_BUILD_ROOT%{_bindir}
cp -p man/pdfjam.1 $RPM_BUILD_ROOT%{_mandir}/man1

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md pdfjam.pdf
%config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/pdfjam.conf
%attr(755,root,root) %{_bindir}/pdfjam
%{_mandir}/man1/pdfjam.1*
