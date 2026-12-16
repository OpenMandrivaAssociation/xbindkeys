Summary:	Link keyboard and mouse input events with shell commands
Name:		xbindkeys
Version:	1.8.7
Release:	3
License:	GPL
Group:		System/X11
URL:		https://www.nongnu.org/xbindkeys/xbindkeys.html
Source:		%{name}-%{version}.tar.gz
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	pkgconfig(x11) 
BuildRequires:  pkgconfig(guile-1.8)
# (for xbindkey_show)
Requires:	tk
Requires: guile1.8-runtime

%description
%{name} is a program that allows you to launch shell commands with
your keyboard or your mouse under X Window. It links commands to keys
or mouse buttons, using a configuration file. It's independent of the
window manager and can capture all keyboard keys (e.g. Power, Wake...).

%prep
%autosetup -p1
%build
# Guile 1.8 headers declare gsubr callbacks as SCM (*func)(). C23
# reads that as SCM (*)(void), and the wrappers take SCM arguments.
export CFLAGS="%{optflags} -std=gnu17"
%configure
%make_build

%install
%make_install

%files
%doc AUTHORS BUGS ChangeLog README
%{_bindir}/*
%{_mandir}/man?/*
