import path from 'node:path'
import fs from 'node:fs'
export default function(pi) {
 pi.on('tool_call',async(evt,ctx)=>{
  const root=fs.realpathSync(ctx.cwd)
  const p=path.resolve(root,evt.input.path||'.')
  if(evt.toolName==='write' && p===path.join(root,'BRIEF.md') && !fs.existsSync(p))return
  if(['read','ls','find','grep'].includes(evt.toolName)&&fs.existsSync(p)){
   const r=path.relative(root,fs.realpathSync(p))
   if(!r.startsWith('..')&&!path.isAbsolute(r)&&!r.split(path.sep).includes('.git'))return
  }
  return {block:true,reason:'Read only inside this repository. Only BRIEF.md may be created.'}
 })
}
