' DHOOL BILE launcher: opens the clinic app in its own window (no internet needed)
Option Explicit
Dim sh, fs, d, u, p, args, ok
Set sh = CreateObject("WScript.Shell")
Set fs = CreateObject("Scripting.FileSystemObject")
d = fs.GetParentFolderName(WScript.ScriptFullName)
u = "file:///" & Replace(Replace(d & "\app\index.html", "\", "/"), " ", "%20") & "?v=" & CStr(Int(Timer))
p = sh.ExpandEnvironmentStrings("%LOCALAPPDATA%") & "\DHOOL BILE Data"
args = " --app=""" & u & """ --user-data-dir=""" & p & """ --no-first-run --no-default-browser-check --disable-features=msEdgeSidebarV2"
ok = False
On Error Resume Next
sh.Run "msedge" & args, 1, False
If Err.Number = 0 Then ok = True
Err.Clear
If Not ok Then
  sh.Run "chrome" & args, 1, False
  If Err.Number = 0 Then ok = True
  Err.Clear
End If
If Not ok Then sh.Run """" & d & "\app\index.html""", 1, False
