@echo off
setlocal
pushd "%~dp0" || exit /b 1
call mvnw.cmd -B -ntp test %*
set "result=%ERRORLEVEL%"
popd
exit /b %result%
