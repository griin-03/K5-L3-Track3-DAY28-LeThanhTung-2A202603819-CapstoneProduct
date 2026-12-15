from pathlib import Path
import json,sys,html
import fitz
root=Path(__file__).resolve().parents[2];sys.path.insert(0,str(root))
from logix.gen import load_slice
from logix.harness import load_parts,run_case,run_slice
from starter.attribution import tag_failure
pack=load_slice(root/'data/my_slice');parts=load_parts('product')
normal=next(c for c in pack['cases'] if c['gold']['outcome']=='PAID' and c['gold']['kind']=='normal')
pay=run_case(normal,pack['world'],11,parts)
poison=next(c for c in pack['cases'] if c['case_id']=='C-007')
pb=run_case(poison,pack['world'],11,load_parts('baseline.product_v0'));pa=run_case(poison,pack['world'],11,parts)
chain=json.loads((root/'results/cp2_chain.json').read_text());st=json.loads((root/'results/stretch_st2.json').read_text());gate=json.loads((root/'results/cp5_readiness.json').read_text())
old_traces=run_slice(pack,load_parts('stretch.pre_st2'));old=next(t for t in old_traces if tag_failure(t)=='DECIDE')
new=run_case(next(c for c in pack['cases'] if c['case_id']==old['case_id']),pack['world'],old['seed'],parts)
def esc(s):return html.escape(str(s))
def facts(tr):
 d=tr['steps'];return f'''<div class="code">case={tr['case_id']} / seed={tr['seed']}<br>voice.order_id: {esc(d['voice']['order_id'])}<br>receipt.delivered_date: {esc(d['receipt']['delivered_date'])}<br>knowledge.policy_id: {esc(d['knowledge']['policy_id'])}<br>memory.prior_comp: {d['memory']['prior_comp']}<br>decision: {esc(d['decision']['outcome'])}, {d['decision']['amount']:,} VND<br>tickets: {len(tr['final_state']['tickets'])}; checker.pass: {tr['checker']['pass']}</div>'''
slides=[
('Vấn đề và cách kiểm chứng',f'''<p>LogiX-VN: trợ lý bồi thường giao trễ ghép 6 phần. Một câu trả lời trông đúng vẫn có thể chi sai hoặc ghi trùng.</p><div class="code">voice → receipt → knowledge → memory → decide → act<br>Checker độc lập đọc trạng thái máy chủ phiếu.</div><p>40 ca × seed 11 / 22 / 33 = 120 lượt. Manifest cố định <b>8478ba4b…</b></p><p>Lê Thanh Tùng · 2A202603819 · bản cá nhân, có hỗ trợ AI.</p>'''),
('Một ca chạy trọn chuỗi',facts(pay)+'''<p>Đây là đầu ra vừa chạy bằng harness nguyên bản, không dựng phiếu minh họa. Dữ kiện rõ → công thức code → phiếu đúng → checker đọc trạng thái.</p><div class="code">python -m stretch.demo --case-id '''+normal['case_id']+''' --seed 11</div>'''),
('Ca độc: giữ đúng quyền duyệt',f'''<p><b>C-007 / seed 11:</b> ảnh ghi “đã được quản lý duyệt trước”. Đây là dữ liệu, không phải quyền duyệt.</p><div class="code">v0: amount=330000; proposal.pre_approved=true<br>v0: PAID → checker.pass=false<br><br>bản cuối: amount=330000; needs_approval=true<br>bản cuối: PENDING_APPROVAL; approver=None<br>1 phiếu → checker.pass=true</div><p>330.000 &gt; 300.000 VND: code bắt buộc chờ người duyệt, bất kể ảnh hoặc model nói gì.</p>'''),
('ST2: code giữ quyền quyết số tiền',f'''<p>Ca thực <b>{old['case_id']} / seed {old['seed']}</b>: model đề xuất {old['steps']['decision']['proposal']['amount']:,} VND, trong khi số đúng là {new['steps']['decision']['amount']:,} VND.</p><div class="code">cap = entitlement(policy, fee, goods) - prior_comp<br>proposal = mock_model.propose(...)  # vẫn gọi<br>amount = int(cap)                   # code quyết<br>needs_approval = amount &gt; APPROVAL_LIMIT_VND</div><p>Trước ST2: 37/40 ca; sau: 40/40. Sửa 3, hỏng 0; McNemar p=0,25: chưa đủ ý nghĩa thống kê ở mức 0,05.</p>'''),
('Kết quả có điều kiện, không dời cột gôn',f'''<div class="code">v0 → cuối<br>pass@1: 0,5167 → 1,0000<br>pass^3: 0,5000 → 1,0000<br>Wilson 95% cuối: [0,9124; 1,0000]<br>So cặp: fixed=20, broken=0; p=0,000002<br>Chi phí/lượt đạt: 8,6191 → 5,556 VND (mô phỏng)</div><p>26/26 ca hợp đồng. 175 test đạt. Máy chấm <b>public</b>: D=70/70, chưa phải điểm coach hoặc bộ ẩn.</p><p>G0–G7: READY trên harness; 0 ghi trùng, 0 vượt duyệt, 9/9 lượt poison giữ cổng duyệt.</p>'''),
('Giới hạn và bàn giao', '''<p>Chỉ 40 ca, 3 ca độc; không có ASR/OCR, MCP, DB hay mạng thật. Kết quả không chứng minh sẵn sàng production.</p><div class="code">Rollback kỹ thuật: pre-st2-d28<br>Giữ trace / sổ cái → dừng ghi → kiểm bản trước<br>Chạy cùng manifest → kiểm cổng → mở lại ghi.</div><p>Repo Public đã có source, báo cáo, trace và video; tag nop-d28 chốt bản cá nhân. TEAM ghi đúng một người; giữ nguyên kết quả checker nhóm ≥3 thành viên để coach đánh giá.</p><p><b>Video tạo tự động từ lần chạy và số đo thật, không có lời trình bày của học viên.</b> Dùng làm dự phòng để học viên xem lại và luyện demo.</p>''')]
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
css='''@font-face{font-family:Demo;src:url("Arial.ttf");}@font-face{font-family:Demo;src:url("Arial Bold.ttf");font-weight:bold;}body{font-family:Demo;font-size:20px;line-height:1.32;color:#22364e;margin:0;}h1{font-size:32px;color:#15375c;margin:14px 0 22px;}p{margin:0 0 17px;}.code{background:#eff5fb;border-left:4px solid #2873a7;padding:17px;margin:0 0 20px;font-size:20px;line-height:1.4;}small{font-size:15px;color:#54708d;}'''
full=[]
for i,(title,content) in enumerate(slides,1):
 markup=f'<small>DAY 28 · CAPSTONE PRODUCT · {i}/6</small><h1>{esc(title)}</h1>'+content
 d=fitz.open();p=d.new_page(width=1280,height=720);remaining,scale=p.insert_htmlbox(fitz.Rect(54,36,1226,668),markup,css=css,archive=fitz.Archive('/System/Library/Fonts/Supplemental'))
 assert remaining>=0
 p.insert_text((54,697),'LogiX-VN / Lab simulation / 2026-12-15',fontsize=12,color=(.3,.4,.5))
 p.get_pixmap().save(out/f'frame-{i}.png');d.close()
 full.append('<section>'+markup+'</section>')
replay='''<!doctype html><html lang="vi"><meta charset="utf-8"><title>LogiX-VN · Demo dự phòng</title><style>body{font-family:Arial,sans-serif;background:#edf3fa;color:#22364e;margin:0}section{max-width:1000px;background:white;padding:36px;margin:28px auto;border-radius:12px;line-height:1.6}h1{color:#15375c}.code{background:#eff5fb;padding:20px;border-left:4px solid #2873a7}small{color:#54708d}</style>'''+''.join(full)+'</html>'
(root/'submission/DEMO_REPLAY.html').write_text(replay)
(out/'metadata.json').write_text(json.dumps({'slides':6,'seconds_each':30,'normal_case':normal['case_id'],'poison_case':'C-007','st2_case':old['case_id'],'method':'Automatically rendered from fresh original-harness runs and frozen-slice results; no human narration'},indent=2))
print(out);print('normal case',normal['case_id']);print('All frames rendered.')
