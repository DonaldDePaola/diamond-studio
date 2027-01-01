import zipfile, pathlib, hashlib, subprocess, json, random, numpy as np
root=pathlib.Path(__file__).parent
out=root; (out/'audio').mkdir(parents=True,exist_ok=True)
sources={
'frank':('Frankensnare','https://audizer.com/free-drum-kits/frankensnare/','Karoryfer Samples'),
'acoustic-snares':('Acoustic Snares','https://audizer.com/free-drum-kits/acoustic-snares/','Karoryfer Samples and Versilian Studios'),
'gogodze-seventies':('Gogodze Seventies','https://audizer.com/free-drum-kits/gogodze-seventies/','Karoryfer Samples')}
selection={
'frank':['Alder 20x12','Aluminum 14x8','Ash 10x6','Birch 13x9','Birch 14x8','Mahogany 22x5','Maple 14x5','Maple 14x6.5','Maple Muted','Mystery Wood 14x5','Sapele 16x7','Steel 12x5','Ziggurat'],
'acoustic-snares':['Big 14','Dirty 13','Dirty 14','Giant 22','Jazz Muted','Jazz Snare','Rope Snare','Rope Snare Low','Seventies Snare','Studio Snare','Studio Snare 2'],
'gogodze-seventies':['Snare','Snare Edge']}
records=[]
for key,names in selection.items():
 zpath=root/(key+'.zip')
 with zipfile.ZipFile(zpath) as z:
  lic=z.read(next(n for n in z.namelist() if n.endswith('LICENSE.txt'))).decode()
  assert 'CC0' in lic
  for name in names:
   target=sources[key][0]+' - '+name+' (medium).wav'
   p=next(n for n in z.namelist() if n.endswith('/Snares/'+target))
   b=z.read(p)
   x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','pipe:0','-f','f32le','-acodec','pcm_f32le','pipe:1'],input=b),dtype='<f4').reshape(-1,2).copy()
   peak=float(np.max(np.abs(x)))
   onset=int(np.argmax(np.max(np.abs(x),axis=1)>peak*0.03))
   window=x[onset:onset+9600]
   rms=float(np.sqrt(np.mean(window**2)))
   records.append(dict(pack=key,name=name,file=p,source=sources[key][1],credit=sources[key][2],zip_sha256=hashlib.sha256(zpath.read_bytes()).hexdigest(),source_sha256=hashlib.sha256(b).hexdigest(),x=x,peak=peak,rms=rms,original_length=len(x)/48000))
# Common target from crest factor; maintain >=2 dB peak headroom for every one.
target=min(10**(-22/20),min(r['rms']*10**(-2/20)/r['peak'] for r in records))
random.Random(7501).shuffle(records)
manifest=[]
for i,r in enumerate(records,1):
 x=r.pop('x'); peak=r.pop('peak'); rms=r.pop('rms'); gain=target/rms
 x=(x*gain).astype('<f4')
 id=f'S{i:02}'
 p=out/'audio'/f'{id}.flac'
 subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','pipe:0','-c:a','flac','-sample_fmt','s32','-bits_per_raw_sample','24',str(p)],input=x.tobytes(),check=True)
 manifest.append(dict(id=id,**r,license='CC0-1.0',gain_db=round(20*np.log10(gain),3),peak_db=round(20*np.log10(float(np.max(np.abs(x)))),3),active_rms_db=round(20*np.log10(target),3),audio=f'audio/{id}.flac',sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
print(len(manifest),'clips, rms',20*np.log10(target),'dBFS', 'bytes',sum(p.stat().st_size for p in (out/'audio').glob('*')))
