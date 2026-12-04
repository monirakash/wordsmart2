import pdfplumber, re, json, sys
from pdfminer.pdffont import PDFCIDFont
PDFCIDFont.to_unichr=lambda self,cid: f"\x00{cid}\x01"

G={871:'অ',872:'আ',873:'ই',874:'ঈ',875:'উ',877:'ঋ',879:'এ',880:'ঐ',881:'ও',885:'ক',886:'খ',887:'গ',888:'ঘ',889:'ঙ',890:'চ',891:'ছ',892:'জ',893:'ঝ',895:'ট',896:'ঠ',897:'ড',898:'ঢ',899:'ণ',900:'ত',901:'থ',902:'দ',903:'ধ',904:'ন',905:'প',906:'ফ',907:'ব',908:'ভ',909:'ম',910:'য',911:'র',912:'ল',913:'শ',914:'ষ',915:'স',916:'হ',917:'ড়',918:'ঢ়',919:'য়',
922:'া',923:'PRE_ি',924:'PRE_ি',925:'PRE_ি',930:'ী',931:'ী',932:'ু',934:'ু',935:'ূ',936:'ৃ',940:'PRE_ে',941:'PRE_ে',942:'PRE_ৈ',943:'PRE_ৈ',946:'্',947:'ৎ',948:'ৗ',950:'ঁ',951:'ঁ',952:'ং',953:'ঃ',954:'REPH',955:'ীREPH',
959:'ক্র',962:'গ্র',963:'ঘ্র',975:'ত্র',978:'দ্র',981:'প্র',983:'ব্র',984:'ভ্র',985:'ম্র',988:'শ্র',990:'স্র',991:'হ্র',992:'ক্ষ',993:'জ্ঞ',995:'ক্ষ্ণ',996:'ক্ষ্ম',1001:'চ্ছ্ব',1002:'জ্জ্ব',1004:'ত্ত্ব',1011:'ন্ত্ব',1012:'ন্ত্র',1014:'ন্দ্র',1016:'ম্প্র',1018:'ঙ্ক্র',1020:'ষ্প্র',1022:'স্ট্র',1023:'স্ত্র',1027:'ক্ক',1029:'ক্ত',1031:'ক্ব',1033:'ক্ল',1034:'ক্স',1036:'গ্ধ',1037:'গ্ন',1039:'গ্ম',1042:'ঙ্ক',1043:'ঙ্খ',1044:'ঙ্গ',1045:'ঙ্ঘ',1047:'চ্চ',1048:'চ্ছ',1050:'জ্জ',1052:'জ্ব',1053:'ঞ্চ',1054:'ঞ্ছ',1055:'ঞ্জ',1057:'ট্ট',1061:'ণ্ঠ',1062:'ণ্ড',1064:'ণ্ণ',1067:'ত্ত',1068:'ত্থ',1069:'ত্ন',1070:'ত্ম',1071:'ত্ব',1075:'দ্দ',1076:'দ্ধ',1077:'দ্ব',1078:'দ্ভ',1079:'দ্ম',1081:'ধ্ব',1085:'ন্ড',1086:'ন্ত',1088:'ন্দ',1089:'ন্ধ',1090:'ন্ন',1091:'ন্ব',1092:'ন্ম',1093:'ন্স',1095:'প্ত',1096:'প্ন',1098:'প্ল',1103:'ব্দ',1104:'ব্ধ',1105:'ব্ব',1108:'ম্ন',1109:'ম্প',1111:'ম্ব',1112:'ম্ভ',1113:'ম্ম',1117:'ল্ট',1119:'ল্প',1123:'ল্ল',1125:'শ্চ',1128:'শ্ন',1129:'শ্ব',1131:'শ্ল',1132:'ষ্ক',1133:'ষ্ট',1134:'ষ্ঠ',1135:'ষ্ণ',1136:'ষ্প',1140:'স্ক',1143:'স্ত',1144:'স্থ',1145:'স্ন',1146:'স্প',1147:'স্ফ',1148:'স্ম',1150:'স্ব',1152:'হ্ন',1154:'হ্ল',1155:'হ্ব',1181:'্য',
4296:'রু',4297:'রূ',4298:'হৃ',4309:'গু',4310:'শু',4415:'স্তু',4416:'ন্তু',4666:'ত্রু',4670:'দ্রু',4679:'ভ্রূ',4685:'হু',169:'—'}
CONS=set('কখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলশষসহড়ঢ়য়')
def is_base(t): return t and t[0] in CONS
def fix(tokens):
    # tokens: list of strings (mapped glyphs or plain chars)
    out=[]; i=0; n=len(tokens)
    toks=[]
    for t in tokens:
        if t=='ীREPH': toks+=['ী','REPH_AFTER']
        else: toks.append(t)
    tokens=toks; n=len(tokens)
    # pass1: move pre-base matras after their cluster
    res=[]; i=0
    while i<n:
        t=tokens[i]
        if t.startswith('PRE_'):
            m=t[4:]; j=i+1; cl=[]
            if j<n and is_base(tokens[j]):
                cl.append(tokens[j]); j+=1
                while j<n and (tokens[j]=='্য' or (tokens[j]=='্' and j+1<n and is_base(tokens[j+1])) or tokens[j] in ('়',)):
                    if tokens[j]=='্': cl+= [tokens[j],tokens[j+1]]; j+=2
                    else: cl.append(tokens[j]); j+=1
                res+=cl+[m]; i=j; continue
            res.append(m); i+=1; continue
        res.append(t); i+=1
    # pass2: reph — if followed by base keep (becomes র্ before), else move before preceding cluster
    out=[]
    for k,t in enumerate(res):
        if t in('REPH','REPH_AFTER'):
            nxt=res[k+1] if k+1<len(res) else ''
            # move back: find start of previous cluster in out
            j=len(out)-1
            while j>=0 and not is_base(out[j]): j-=1
            # include preceding hasant-joined consonants
            while j-2>=0 and out[j-1]=='্' and is_base(out[j-2]): j-=2
            if j>=0: out.insert(j,'র্')
            else: out.append('র্')
            continue
        out.append(t)
    s=''.join(out)
    s=s.replace('ো','ো').replace('ে'+'া','ো').replace('ে'+'ৗ','ৌ')
    return s

def row_text_lines(chars):
    idx={id(c):i for i,c in enumerate(chars)}
    srt=sorted(chars,key=lambda c:c['top'])
    lines=[]
    for c in srt:
        if lines and c['top']-lines[-1][-1]['top']<5: lines[-1].append(c)
        else: lines.append([c])
    return [sorted(l,key=lambda c:idx[id(c)]) for l in lines]

pdf=pdfplumber.open(sys.argv[1])
rows=[]
for pi,p in enumerate(pdf.pages):
    chars=p.chars
    anchors=[]
    # row numbers: bold digits at x<58
    nums={}
    for c in chars:
        if c['x0']<58 and c['text'].isdigit() and 'Bold' in c['fontname']:
            nums.setdefault(round(c['top']),[]).append(c)
    for t in sorted(nums):
        txt=''.join(c['text'] for c in sorted(nums[t],key=lambda c:c['x0']))
        anchors.append((t,int(txt)))
    for ai,(top,num) in enumerate(anchors):
        bot=anchors[ai+1][0]-1 if ai+1<len(anchors) else 9999
        rc=[c for c in chars if top-3<=c['top']<bot-2]
        cols={'w':[], 'e':[], 'b':[], 'x':[]}
        for c in rc:
            x=c['x0']
            if x<58: continue
            elif x<150: cols['w'].append(c)
            elif x<284: cols['e'].append(c)
            elif x<400: cols['b'].append(c)
            else: cols['x'].append(c)
        word=[];pron=[]
        for ln in row_text_lines(cols['w']):
            bold=''.join(c['text'] for c in ln if 'Bold' in c['fontname']).strip()
            reg=''.join(c['text'] for c in ln if 'Bold' not in c['fontname']).strip()
            if bold: word.append(bold)
            if reg: pron.append(reg)
        def join(lines):
            s=''
            for l in lines:
                l=l.strip()
                if not l: continue
                if s.endswith('-'): s+=l
                elif s: s+=' '+l
                else: s=l
            return s
        eng=join([''.join(c['text'] for c in ln) for ln in row_text_lines(cols['e'])])
        ex=join([''.join(c['text'] for c in ln) for ln in row_text_lines(cols['x'])])
        blines=[]
        for ln in row_text_lines(cols['b']):
            toks=[]
            for c in ln:
                t=c['text']
                m=re.fullmatch(r'\x00(\d+)\x01',t)
                if m:
                    g=int(m.group(1))
                    toks.append(G.get(g,f'<{g}>'))
                else: toks.append(t)
            blines.append(fix(toks))
        bn=re.sub(r'\s+',' ',' '.join(blines)).strip()
        rows.append({'n':num,'word':' '.join(word),'pron':'-'.join(pron) if pron else '','en':eng,'bn':bn,'ex':ex,'page':pi+1})
json.dump(rows,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(len(rows))
