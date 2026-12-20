Unicode true
!include "MUI2.nsh"
Name "DHOOL BILE Dental Clinic"
OutFile "DHOOL-BILE-Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\DHOOL BILE"
RequestExecutionLevel user
SetCompressor /SOLID lzma
VIProductVersion "@VER@.0"
VIAddVersionKey "ProductName" "DHOOL BILE Dental Clinic"
VIAddVersionKey "FileDescription" "DHOOL BILE Dental Clinic Setup"
VIAddVersionKey "FileVersion" "@VER@"
VIAddVersionKey "ProductVersion" "@VER@"
VIAddVersionKey "CompanyName" "DHOOL BILE Dental Clinic"
VIAddVersionKey "LegalCopyright" "DHOOL BILE Dental Clinic"
!define MUI_ICON "stage\dhoolbile.ico"
!define MUI_UNICON "stage\dhoolbile.ico"
!define MUI_WELCOMEPAGE_TITLE "DHOOL BILE Dental Clinic"
!define MUI_WELCOMEPAGE_TEXT "This will install the DHOOL BILE clinic program on this computer.$\r$\n$\r$\nIt works without internet. Your data is saved on this computer, and a backup file is saved every day in Documents\DHOOL BILE Backups.$\r$\n$\r$\nClick Next to continue."
!define MUI_FINISHPAGE_RUN "$INSTDIR\DHOOL BILE.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Open DHOOL BILE now"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

Section "Install"
  nsExec::Exec 'taskkill /IM "DHOOL BILE.exe" /F'
  Pop $0
  Sleep 800
  RMDir /r "$INSTDIR\resources"
  SetOutPath "$INSTDIR"
  File /r "stage\*.*"
  Delete "$DESKTOP\DHOOL BILE.lnk"
  CreateShortCut "$DESKTOP\DHOOL BILE.lnk" "$INSTDIR\DHOOL BILE.exe" "" "$INSTDIR\dhoolbile.ico" 0
  CreateDirectory "$SMPROGRAMS\DHOOL BILE"
  CreateShortCut "$SMPROGRAMS\DHOOL BILE\DHOOL BILE.lnk" "$INSTDIR\DHOOL BILE.exe" "" "$INSTDIR\dhoolbile.ico" 0
  CreateShortCut "$SMPROGRAMS\DHOOL BILE\Uninstall DHOOL BILE.lnk" "$INSTDIR\Uninstall.exe"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "DisplayName" "DHOOL BILE Dental Clinic"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "DisplayIcon" "$INSTDIR\dhoolbile.ico"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "Publisher" "DHOOL BILE Dental Clinic"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "DisplayVersion" "@VER@"
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE" "NoRepair" 1
SectionEnd

Section "Uninstall"
  ; The clinic data (in %APPDATA%\DHOOL BILE) and the backups in Documents are kept on purpose.
  nsExec::Exec 'taskkill /IM "DHOOL BILE.exe" /F'
  Pop $0
  Delete "$DESKTOP\DHOOL BILE.lnk"
  RMDir /r "$SMPROGRAMS\DHOOL BILE"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\DHOOLBILE"
SectionEnd
