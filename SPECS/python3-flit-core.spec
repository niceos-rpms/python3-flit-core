Name:           python3-flit-core
Version:        3.12.0
Release:        1%{?dist}
Summary:        A minimal PEP 517 build backend for Python packages
Summary(ru):    Минимальный PEP 517 backend для сборки Python-пакетов
License:        MIT
URL:            https://pypi.org/project/flit-core
Source0:        https://pypi.org/packages/source/f/flit-core/flit_core-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip

Requires:       python3

%description
flit-core provides the core functionality used to build Python packages with Flit. It
implements a minimal PEP 517 build backend and handles package metadata and wheel/sdist
generation for Python projects.

%description -l ru
flit-core — библиотека, предоставляющая базовую функциональность для сборки
Python-пакетов. Она реализует минимальный backend PEP 517 и отвечает за работу с
метаданными и генерацию wheel/sdist для Python-проектов.

%prep
%autosetup -n flit_core-%{version}

%build
%{pyproject_wheel}

%install
%{pyproject_install}

%check
%{py3_test}

%files
%defattr(-,root,root)
%{python3_sitelib}/*

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 3.12.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
