import os

ENTRY = '''import {readdirSync,readFileSync,writeFileSync,mkdirSync} from "node:fs";
import {join} from "node:path";
const inDir=process.argv[2]??"/input",outDir=process.argv[3]??"/output";
const name=readdirSync(inDir).find(f=>f.endsWith(".in"));
if(name){
const lines=readFileSync(join(inDir,name),"utf8").split("\\n");
if(lines.at(-1)==="")lines.pop(); // artifact of final newline
if(lines.at(-1)===""||lines.at(-1)==="\\r")lines.pop(); // ignore one trailing blank line
const seen=new Set(),out=[];
for(let i=0;i<lines.length;i++){
let line=lines[i];
if(line.endsWith("\\r"))line=line.slice(0,-1);
if(i===0){out.push(line);continue;}
if(!seen.has(line)){seen.add(line);out.push(line);}
}
mkdirSync(outDir,{recursive:true});
writeFileSync(join(outDir,name.slice(0,-3)+".out"),out.length?out.join("\\n")+"\\n":"");
}
'''

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
