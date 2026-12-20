// DHOOL BILE desktop program: opens the clinic app in its own window, works without internet.
const {app,BrowserWindow,ipcMain,shell,dialog,Menu}=require('electron');
const path=require('path'),fs=require('fs');
app.setAppUserModelId('DHOOL BILE Dental Clinic');
if(!app.requestSingleInstanceLock()){app.quit()}
let win=null;
const setFile=()=>path.join(app.getPath('userData'),'settings.json');
const readSet=()=>{try{return JSON.parse(fs.readFileSync(setFile(),'utf8'))}catch{return{}}};
const writeSet=o=>fs.writeFileSync(setFile(),JSON.stringify(o));
const bkDir=()=>{const d=readSet().bkDir||path.join(app.getPath('documents'),'DHOOL BILE Backups');fs.mkdirSync(d,{recursive:true});return d};
function create(){
 win=new BrowserWindow({width:1366,height:860,minWidth:900,minHeight:600,show:false,title:'DHOOL BILE Dental Clinic',icon:path.join(__dirname,'icon.png'),backgroundColor:'#0d1626',
  webPreferences:{preload:path.join(__dirname,'preload.js'),contextIsolation:true,sandbox:true}});
 Menu.setApplicationMenu(null);
 win.loadFile(path.join(__dirname,'app','index.html'));
 win.once('ready-to-show',()=>{win.maximize();win.show()});
 // WhatsApp, phone and web links open outside the app
 win.webContents.setWindowOpenHandler(({url})=>{if(/^(https?|tel|mailto|whatsapp):/i.test(url))shell.openExternal(url);return{action:'deny'}});
 win.webContents.on('will-navigate',(e,url)=>{if(!url.startsWith('file:')){e.preventDefault();if(/^(https?|tel|mailto|whatsapp):/i.test(url))shell.openExternal(url)}});
 win.webContents.session.on('will-download',(e,item)=>{item.setSaveDialogOptions({defaultPath:path.join(app.getPath('downloads'),item.getFilename())})});
}
app.on('second-instance',()=>{if(win){if(win.isMinimized())win.restore();win.focus()}});
app.whenReady().then(create);
app.on('window-all-closed',()=>app.quit());
ipcMain.handle('print',async(e,o)=>{o=o||{};
 return new Promise(res=>{e.sender.print({silent:!o.dialog,printBackground:true,margins:{marginType:'none'},pageSize:o.a4?'A4':{width:80000,height:Math.round(Math.max(90,o.h||200)*1000)}},(ok,err)=>res({ok,err:err||'',canceled:!ok&&/cancel/i.test(err||'')}))})});
ipcMain.handle('bkSave',async(e,name,data)=>{try{const d=bkDir();fs.writeFileSync(path.join(d,path.basename(name)),data);
 const old=fs.readdirSync(d).filter(f=>/^dhool-bile-backup-.*\.json$/.test(f)).sort().reverse().slice(7);for(const f of old)try{fs.unlinkSync(path.join(d,f))}catch{}
 return{ok:true,dir:d}}catch(err){return{ok:false,err:String(err)}}});
ipcMain.handle('bkDir',()=>bkDir());
ipcMain.handle('bkPick',async()=>{const r=await dialog.showOpenDialog(win,{properties:['openDirectory','createDirectory'],defaultPath:bkDir()});if(r.canceled||!r.filePaths[0])return null;const o=readSet();o.bkDir=r.filePaths[0];writeSet(o);return r.filePaths[0]});
ipcMain.handle('bkOpen',()=>shell.openPath(bkDir()));
