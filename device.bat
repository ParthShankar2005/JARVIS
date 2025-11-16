@echo off
echo Disconnectting old connections...
adb disconnect 
echo Setting up connected devices
adb tcpip 5555
echo Waiting for devices to initialize
timeout 3
FOR /F "token=2" %%G IN ('adb shell ip addr wlan0 ^| find "inet " ') DO set ipfull=%%G
FOR /F "tokens=1 delims=/" %%G IN ("%ipfull%") DO set ip=%%G
echo Connecting to device at %ip%...
adb connect %ip%

@echo off

rem set the IP address of your Android device
set DEVICE_IP=192.168.31.4

rem set the port number for ADB
set PORT=5555

rem Set the path to the ADB executable
set ADB_PATH="adb"

rem Restart the ADB server
%ADB_PATH% kill-server
%ADB_PATH% start-server

rem Connect to the Android device over Wi-Fi
%ADB_PATH% connect %DEVICE_IP%:%PORT%


