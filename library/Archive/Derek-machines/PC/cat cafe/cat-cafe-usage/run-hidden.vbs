' Starts check-usage.ps1 with no visible window and waits for it to finish.
Set shell = CreateObject("WScript.Shell")
folder = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
WScript.Quit shell.Run("powershell.exe -NoProfile -ExecutionPolicy Bypass -File """ & folder & "\check-usage.ps1""", 0, True)
