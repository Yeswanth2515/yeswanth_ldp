@echo off

echo ========================================
echo Building Spring MVC application...
echo ========================================

call mvn package

if errorlevel 1 (
    echo.
    echo BUILD FAILED
    pause
    exit /b 1
)

echo.
echo ========================================
echo Deploying WAR to Tomcat...
echo ========================================

set TOMCAT_HOME=C:\Users\yeswa\Downloads\apache-tomcat-10.1.59-windows-x64\apache-tomcat-10.1.59

if not exist "%TOMCAT_HOME%\webapps" (
    echo.
    echo ERROR: Tomcat webapps folder not found!
    echo Expected:
    echo %TOMCAT_HOME%\webapps
    pause
    exit /b 1
)

copy /Y "target\spring-learning.war" "%TOMCAT_HOME%\webapps\spring-learning.war"

if errorlevel 1 (
    echo.
    echo ERROR: WAR deployment failed.
    pause
    exit /b 1
)

echo.
echo ========================================
echo WAR deployed successfully!
echo ========================================
echo.
echo Application URL:
echo http://localhost:8080/spring-learning/
echo.

pause