Name:           newt
Version:        0.52.24
Release:        1%{?dist}
Summary:        Text mode user interface library and tools
Summary(ru):    Библиотека и утилиты для текстового пользовательского интерфейса

License:        LGPL-2.0-only
URL:            https://pagure.io/newt
Source0:        https://releases.pagure.org/newt/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       slang

BuildRequires:  slang-devel
BuildRequires:  popt-devel

%description
Newt is a programming library for color, text mode, widget-based user interfaces.
It can be used to add windows, forms, and common widgets to terminal
applications. Newt is based on the S-Lang library.

%description -l ru
Newt — библиотека для создания цветных текстовых (TUI) интерфейсов на основе
виджетов. Она позволяет добавлять окна, формы и типовые элементы управления в
терминальные приложения. Newt основана на библиотеке S-Lang.

%package devel
Summary:        Development files for the newt library
Summary(ru):    Файлы разработки для библиотеки newt
Requires:       %{name} = %{version}

%description -n %{name}-devel
This subpackage contains header files, the linker symlink, and pkg-config
metadata needed to build applications using the newt library.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы, линковочный symlink и метаданные
pkg-config, необходимые для сборки приложений, использующих библиотеку newt.

%package python3
Summary:        Python 3 bindings for the newt library
Summary(ru):    Привязки Python 3 для библиотеки newt
Requires:       %{name} = %{version}
Requires:       python3
Provides:       python3-newt = %{version}

%description -n %{name}-python3
This subpackage provides Python 3 bindings for the newt library.

%description -l ru -n %{name}-python3
Подпакет предоставляет привязки Python 3 для библиотеки newt.

%prep
%setup -q -n %{name}-%{version}

%build
sed -e '/install -m 644 $(LIBNEWT)/ s/^/#/' \
    -e '/$(LIBNEWT):/,/rv/ s/^/#/'          \
    -e 's/$(LIBNEWT)/$(LIBNEWTSH)/g'        \
    -i Makefile.in

%configure --prefix=/usr \
    --with-gpm-support \
    --with-python=python3.12

%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
find %{buildroot} -name '*.a'  -delete

%check
make %{?_smp_mflags} test

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%attr(0755,root,root) %{_libdir}/libnewt.so.0*
%{_bindir}/*
%{_datadir}/*

%files -n %{name}-devel
%{_includedir}/*
%{_libdir}/whiptcl.so
%{_libdir}/libnewt.so
%{_libdir}/pkgconfig/*.pc

%files -n %{name}-python3
%{python3_sitearch}/_snack.so
%{python3_sitearch}/snack.py

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 0.52.24-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
