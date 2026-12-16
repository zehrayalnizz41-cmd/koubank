const fs=require('fs'),vm=require('vm'),assert=require('assert');
const elements={app:{},nav:{},'#crumb':{},'#rolelabel':{},'#avatar':{}};
const values={};
const context={console,Date,Math,JSON,Number,String,Array,Object,Set,Blob,URL,setTimeout,window:{scrollTo(){},print(){}},localStorage:{getItem(){return null},setItem(){}},document:{querySelector(x){return elements[x]||elements[x.slice(1)]||(elements[x]={})},getElementById(x){return {value:values[x]??''}}}};
vm.createContext(context);
for(const f of ['content.js','academy.js','app.js'])vm.runInContext(fs.readFileSync(__dirname+'/'+f,'utf8'),context);
const run=s=>vm.runInContext(s,context);
assert.equal(run('modules.length'),33);assert.equal(run('academy.length'),15);assert.equal(run('academy.reduce((s,x)=>s+x.questions.length,0)'),150);
assert.equal(run('state.customers.length'),50);assert.equal(run('state.accounts.length'),50);
for(let i=0;i<33;i++){run('openTask('+i+')');assert(elements.app.innerHTML.includes(run('modules['+i+'][1]')))}
for(let i=0;i<15;i++){run('openTask('+i+');setTab("quiz");academy[active].questions.forEach((q,j)=>draftAnswer(j,q.correct));submitQuiz()');assert.equal(run('state.results['+i+'].score'),100)}
run('openTask(0);setTab("activity")');Object.assign(values,{recipient:'İnsan kaynakları',detail:'Erişim onayı eksiktir. Kontrol ve bilgilendirme rica ederim.'});run('submitActivity()');assert(run('state.requests.length')===1);
function op(i,v){Object.keys(values).forEach(k=>delete values[k]);Object.assign(values,v);run('openTask('+i+');submitOperation()');assert.equal(run('state.results['+i+'].score'),100,'operation '+i)}
op(15,{name:'İpek Uzun',type:'Bireysel',verified:'Doğrulandı'});
op(16,{customer:'M0001',currency:'USD',type:'Vadesiz'});
op(17,{from:'SIM-0001',direction:'Yatırma',amount:'85000'});
assert.equal(run('state.cash'),2585000);assert.equal(run('state.accounts[0].balance'),370750);
run('submitOperation()');assert.equal(run('state.cash'),2585000);
op(18,{from:'SIM-0001',to:'SIM-0002',amount:'75000',kind:'Havale'});
assert.equal(run('state.accounts[1].balance'),162450);
op(19,{from:'SIM-0001',amount:'150000',rate:'35',days:'32',tax:'15',answer:(150000*.35*32/365*.85).toFixed(2)});
op(20,{card:'K-0021',kind:'Bloke et'});assert.equal(run('state.cards[0].status'),'Bloke');
op(21,{customer:'M0002',amount:'150000',months:'12',rate:'3',income:'65000',debt:'12000',answer:(150000*.03/(1-Math.pow(1.03,-12))).toFixed(2),decision:'Yetkili incelemeye ilet'});
op(22,{customer:'M0005',amount:'15000000',margin:'10',equity:'37.5',current:'1.4',detail:'Cari oran ve nakit akışı incelenecek.',decision:'Yetkili kredi incelemesine ilet'});
op(23,{from:'SIM-0001',to:'SIM-0051',amount:'1500',rate:'43.25',answer:'64875',kind:'Müşteri döviz alışı'});
op(24,{from:'SIM-0001',kind:'KOU-FON',amount:'200',answer:'25000',decision:'Yapıldı'});
op(25,{customer:'M0006',kind:'Çek',amount:'485000',verified:'Doğrulandı',document:'DEMO-1'});
op(26,{customer:'M0005',amount:'485000',rate:'2.5',answer:'472875',decision:'Kontrol edildi'});
op(27,{customer:'M0002',kind:'Konut',amount:'8750',coverage:'2500000',decision:'Açıklandı'});
op(28,{from:'SIM-0005',to:'SIM-0006',amount:'785000',detail:'Yetki limiti aşıldığı için onay talep edilir.'});
assert.equal(run('state.accounts[4].balance'),12850000);
op(29,{debit:'Kasa',credit:'Müşteri mevduatı',amount:'85000'});
for(let i=30;i<33;i++){run('openTask('+i+');for(let j=0;j<5;j++)chooseCase(0)');assert.equal(run('state.results['+i+'].score'),100)}
for(let i=1;i<=3;i++){run('openMessage('+i+')');assert(elements.app.innerHTML.includes('Atanan görev planı'));assert(run('state.messages['+(i-1)+'].read'));values.reply='Görev planını aldım, teşekkür ederim.';run('replyMessage()');assert.equal(run('state.messages['+(i-1)+'].reply.length'),1);run('completeAssignment()')}
assert.equal(run('state.sent.length'),6);
assert.equal(run('opsQuestions.reduce((s,x)=>s+x.length,0)'),45);
for(let i=15;i<30;i++){run('openTask('+i+');setTab("check");opsQuestions[active-15].forEach((q,j)=>opAnswer(j,q.correct));submitOpQuiz()');assert.equal(run('state.drafts['+i+'].opScore'),100)}

run('switchRole();approval(0,true)');assert.equal(run('state.accounts[4].balance'),12065000);assert.equal(run('state.approvals[0].status'),'Onaylandı');run('approval(0,true)');assert.equal(run('state.accounts[4].balance'),12065000);
Object.assign(values,{studentId:'S002',studentName:'Örnek İkinci',className:'Bankacılık 1'});run('addProfile()');assert.equal(run('done()'),0);assert.equal(run('state.accounts[0].balance'),285750);run('chooseProfile("S001")');assert.equal(run('done()'),33);
run('go("report");go("bank");bankView("customers");bankView("ledger");bankView("products");bankView("approvals")');
console.log('PASS: 33 modules, 195 questions, 15 operations, 3 cases, 3 message plans, approval and profile isolation.');
