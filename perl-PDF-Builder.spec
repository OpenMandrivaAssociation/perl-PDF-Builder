%define	modname	PDF-Builder
# These modules are use'd only in the optional TIFF/PNG backends, after
# the caller has already checked that they are installed. The pure-Perl
# image paths do not need them, and the packages are not in cooker.
%global __requires_exclude ^perl\\((Graphics::TIFF|Image::PNG::Const|Image::PNG::Libpng)\\)$

Summary:	Create and modify PDF documents
Name:		perl-PDF-Builder
Version:	3.028
Release:	1
License:	LGPL-2.1-or-later AND MIT AND Artistic-1.0-Perl
Group:		Development/Perl
URL:		https://metacpan.org/dist/PDF-Builder
Source0:	https://cpan.metacpan.org/authors/id/P/PM/PMPERRY/%{modname}-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	make
BuildRequires:	perl-devel
BuildRequires:	perl(Compress::Zlib)
BuildRequires:	perl(ExtUtils::MakeMaker)
BuildRequires:	perl(Font::TTF) >= 1.04
BuildRequires:	perl(Math::Trig)
BuildRequires:	perl(Test::Exception)
BuildRequires:	perl(Test::Memory::Cycle)
Requires:	perl(Math::Trig)

%description
PDF::Builder creates and edits PDF files. It continues the PDF::API2
interface. Some modules in the tree are MIT or the Perl Artistic
license; the rest is LGPL-2.1-or-later.

gscan2pdf 2.13 uses this module for PDF annotations.

%prep
%setup -qn %{modname}-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor
%make

%check
%make test

%install
%makeinstall_std
find %{buildroot} -name perllocal.pod -delete
find %{buildroot} -name .packlist -delete
find %{buildroot} -depth -type d -empty -delete

%files
%doc Changes README.md LICENSE SECURITY.md
%dir %{perl_vendorlib}/PDF
%{perl_vendorlib}/PDF/Builder.pm
%{perl_vendorlib}/PDF/Builder
%{_mandir}/man3/*
