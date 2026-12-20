Unicode true
!include "MUI2.nsh"
Name "DHOOL BILE Dental Clinic"
OutFile "DHOOL-BILE-Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\DHOOL BILE"
RequestExecutionLevel user
SetCompressor /SOLID lzma
VIProductVersion "1.8.0.0"
VIAddVersionKey "ProductName" "DHOOL BILE Dental Clinic"
VIAddVersionKey "FileDescription" "DHOOL BILE Dental Clinic Setup"
VIAddVersionKey "FileVersion" "1.8.0"
VIAddVersionKey "ProductVersion" "1.8.0"
VIAddVersionKey "CompanyName" "DHOOL BILE Dental Clinic"
VIAddVersionKey "LegalCopyright" "DHOOL BILE Dental Clinic"
!define MUI_ICON "dhoolbile.ico"
!define MUI_UNICON "dhoolbile.ico"
!define MUI_WELCOMEPAGE_TITLE "DHOOL BILE Dental Clinic"
!define MUI_WELCOMEPAGE_TEXT "This will install the DHOOL BILE clinic system on this computer.$\r$\n$\r$\nIt works without internet. Your data is saved on this computer only, so download a backup every day.$\r$\n$\r$\nClick Next to continue."
!define MUI_FINISHPAGE_RUN
!define MUI_FINISHPAGE_RUN_TEXT "Open DHOOL BILE now"
!define MUI_FINISHPAGE_RUN_FUNCTION RunApp
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

Function RunApp
  Exec '"$SYSDIR\wscript.exe" "$INSTDIR\launch.vbs"'
FunctionEnd

Function CloseRunning
  nsExec::Exec `powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-CimInstance Win32_Process | Where-Object { ($$_.Name -eq 'msedge.exe' -or $$_.Name -eq 'chrome.exe') -and $$_.CommandLine -like '*DHOOL BILE Data*' } | ForEach-Object { Stop-Process -Id $$_.ProcessId -Force -ErrorAction SilentlyContinue }"`
  Pop $0
  Sleep 800
FunctionEnd

Section "Install"
  Call CloseRunning
  SetOutPath "$INSTDIR"
  File "launch.vbs"
  File "dhoolbile.ico"
  SetOutPath "$INSTDIR\app"
  File /r "app\*.*"
  SetOutPath "$INSTDIR"
  CreateShortCut "$DESKTOP\DHOOL BILE.lnk" "$SYSDIR\wscript.exe" '"$INSTDIR\launch.vbs"' "$INSTDIR\dhoolbile.ico" 0
  CreateDirectory "$SMPROGRAMS\DHOOL BILE"
  CreateShortCut "$SMPROGRAMS\DHOOL BILE\DHOOL BILE.lnk" "$SYSDIR\wscript.exe" '"$INSTDIR\launch.vbs"' "$INSTDIR\dhoolbile.ico" 0
  CreateShortCut "$SMPROGRAMS\DHOOL BILE\Uninstall DHOOL BILE.lnk" "$INSTDIR\Uninstall.exe"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "DisplayName" "DHOOL BILE Dental Clinic"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "DisplayIcon" "$INSTDIR\dhoolbile.ico"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "Publisher" "DHOOL BILE Dental Clinic"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "DisplayVersion" "1.8.0"
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "NoRepair" 1
SectionEnd

Section "Uninstall"
  ; The clinic data in %LOCALAPPDATA%\DHOOL BILE Data is kept on purpose.
  Delete "$DESKTOP\DHOOL BILE.lnk"
  RMDir /r "$SMPROGRAMS\DHOOL BILE"
  RMDir /r "$INSTDIR\app"
  Delete "$INSTDIR\launch.vbs"
  Delete "$INSTDIR\dhoolbile.ico"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE"
SectionEnd
