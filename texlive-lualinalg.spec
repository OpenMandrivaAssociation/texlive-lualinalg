%global tl_name lualinalg
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.9
Release:	%{tl_revision}.1
Summary:	A linear algebra package for LuaLaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/lualinalg
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lualinalg.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lualinalg.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The lualinalg package is developed to perform operations on vectors and
matrices defined over the field of real or complex numbers inside LaTeX
documents. It provides flexible ways for defining and displaying vectors
and matrices. No particular environment of LaTeX is required to use
commands in the package. The package is written in Lua, and tex file is
to be compiled with the LuaLaTeX engine. The time required for
calculations is not an issue while compiling with LuaLaTeX. There is no
need to install Lua on the user's system as TeX distributions (TeX Live
or MiKTeX) come bundled with LuaLaTeX. It may also save users' efforts
to copy vectors and matrices from other software (which may not be in
LaTeX-compatible format) and to use them in a tex file. The vectors and
matrices of reasonable size can be handled with ease. The package can be
modified or extended by writing custom Lua programs.

