%global         with_mingw 0
%undefine       _auto_set_build_flags

# RU: Пакет сборочный/архитектурный (для прогона тестов), но итоговые подпакеты могут быть noarch.
# EN: The package is build-archful (to run tests), while resulting subpackages may be noarch.
%global         debug_package %{nil}

Summary:        Compiler and decompiler for working with Device Tree files
Summary(ru):    Компилятор и декомпилятор для работы с файлами формата Device Tree
Name:           dtc
Version:        1.7.2
Release:        1%{?dist}
License:        GPL-2.0-or-later AND (GPL-2.0-or-later OR BSD-2-Clause)
URL:            https://devicetree.org/
Source0:        https://www.kernel.org/pub/software/utils/%{name}/%{name}-%{version}.tar.xz
Patch0001:      https://src.fedoraproject.org/rpms/dtc/raw/rawhide/f/0001-build-fix-Dtools-false-build.patch
Patch0002:     https://src.fedoraproject.org/rpms/dtc/raw/rawhide/f/dtc-Fix-discarded-const-qualifiers.patch


Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm
BuildRequires:  python3-wheel
BuildRequires:  swig

%description
DTC (Device Tree Compiler) compiles Device Tree Source (DTS) files into the
binary Device Tree Blob (DTB) format and can also decompile DTBs back to DTS.
It includes the dtc compiler and related utilities such as dtdiff.

%description -l ru
DTC (Device Tree Compiler) — компилятор, преобразующий текстовые описания
устройств (DTS) в бинарный формат Device Tree (DTB), используемый ядром Linux,
а также выполняющий обратное преобразование. Пакет включает dtc и связанные
утилиты, например dtdiff.

%package -n     libfdt
Summary:        Library for working with Flattened Device Trees
Summary(ru):    Библиотека для работы с Flattened Device Trees
License:        GPL-2.0-or-later OR BSD-2-Clause

%description -n libfdt
libfdt is a runtime library for reading and manipulating Flattened Device Tree
(FDT) blobs.

%description -l ru -n libfdt
libfdt — рантайм-библиотека для чтения и обработки Flattened Device Tree (FDT).

%package -n     libfdt-devel
Summary:        Development files for libfdt
Summary(ru):    Файлы для разработки libfdt
License:        GPL-2.0-or-later OR BSD-2-Clause
Requires:       libfdt = %{version}-%{release}

%description -n libfdt-devel
Header files and development symlinks for building applications that use libfdt.

%description -l ru -n libfdt-devel
Заголовочные файлы и компоненты для разработки приложений, использующих libfdt.

%package -n     libfdt-static
Summary:        Static library for working with Flattened Device Trees
Summary(ru):    Статическая библиотека для работы с Flattened Device Trees (FDT)
License:        GPL-2.0-or-later OR BSD-2-Clause
Requires:       libfdt-devel = %{version}-%{release}

%description -n libfdt-static
The static libfdt library for applications that need static linking.

%description -l ru -n libfdt-static
Статическая библиотека libfdt для приложений, которым требуется статическая линковка.

%package -n     python3-libfdt
Summary:        Python 3 bindings for libfdt
Summary(ru):    Python 3 привязки для libfdt
License:        GPL-2.0-or-later OR BSD-2-Clause
Requires:       libfdt = %{version}-%{release}
BuildArch:      noarch

%description -n python3-libfdt
Python 3 bindings for working with Flattened Device Tree (FDT) blobs via libfdt.

%description -l ru -n python3-libfdt
Python 3 привязки для работы с Flattened Device Tree (FDT) через библиотеку libfdt.

%prep
%autosetup -p1

# RU: Убираем установку egg и добавляем корректный путь установки.
# EN: Avoid installing as an egg and enforce the correct installation root.
sed -i 's@--prefix=$(PREFIX)@--prefix=$(PREFIX) --root=/@' pylibfdt/Makefile.pylibfdt

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%{make_build} EXTRA_CFLAGS="%{build_cflags}" LDFLAGS="%{build_ldflags}"

pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%{make_install} V=1 DESTDIR=%{buildroot} PREFIX=%{buildroot}/%{_prefix} \
                LIBDIR=%{_libdir} BINDIR=%{_bindir} INCLUDEDIR=%{_includedir}
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist libfdt

%ldconfig_scriptlets -n libfdt

%files
%license GPL
%doc Documentation/manual.txt
%{_bindir}/*

%files -n libfdt
%license GPL
%attr(0755,root,root) %{_libdir}/libfdt.so.1*

%files -n libfdt-static
%attr(0644,root,root) %{_libdir}/libfdt.a

%files -n libfdt-devel
%{_includedir}/fdt.h
%{_includedir}/libfdt.h
%{_includedir}/libfdt_env.h
%{_libdir}/libfdt.so

%files -n python3-libfdt
%{python3_sitelib}/*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.7.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
