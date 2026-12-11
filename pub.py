import json,sys,subprocess,os
# args: id title summary src duration_sec date_label
i,title,summary,src,dur,date_label=sys.argv[1:7]; dur=int(float(dur))
os.chdir('/tmp/obsite')
subprocess.run(['cp',src,f'videos/{i}.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(60,dur//3)),'-i',f'videos/{i}.mp4','-frames:v','1','-q:v','3',f'posters/{i}.jpg'],check=True)
sz=os.path.getsize(f'videos/{i}.mp4')/1048576
d=json.load(open('data.json',encoding='utf-8'))
assert i not in [x['id'] for x in d['items']]
d['items'].append({"id":i,"title":title,"summary":summary,"duration":f"{dur//60}:{dur%60:02d}","date_label":date_label,"size_label":f"{sz:.1f} ميجا","dims":"1280×720"})
json.dump(d,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
subprocess.run([sys.executable,'gen.py'],check=True)
print(i,'published',f"{sz:.1f}MB",f"{dur//60}:{dur%60:02d}")
