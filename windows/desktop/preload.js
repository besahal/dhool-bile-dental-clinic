const {contextBridge,ipcRenderer}=require('electron');
contextBridge.exposeInMainWorld('dbileDesk',{
 print:o=>ipcRenderer.invoke('print',o),
 bkSave:(name,data)=>ipcRenderer.invoke('bkSave',name,data),
 bkDir:()=>ipcRenderer.invoke('bkDir'),
 bkPick:()=>ipcRenderer.invoke('bkPick'),
 bkOpen:()=>ipcRenderer.invoke('bkOpen')});
