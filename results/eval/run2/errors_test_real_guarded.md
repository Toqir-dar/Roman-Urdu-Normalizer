# Errors: test_real / guarded

- rows: 394 · CER 0.0533 · WER 0.1400
- rows with any word error: 299
- share of all char edits from the worst 10 rows: **13.9%**; from the worst 10% (39 rows): **38.7%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 0 | 0.0% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 219 | 218 | 0 | 0 | 1 |
| over_corrected | 351 | 348 | 0 | 3 | 0 |
| wrong_fix | 252 | 252 | 0 | 0 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 3× `ki` → gold `ke` / pred `ki`
- 3× `star` → gold `stor` / pred `star`
- 2× `farwari` → gold `february` / pred `farwari`
- 2× `bemari` → gold `beemari` / pred `bemari`
- 2× `zat` → gold `zaat` / pred `zat`
- 2× `pur` → gold `par` / pred `pur`
- 2× `sehne` → gold `sahan` / pred `sehne`
- 2× `ektis` → gold `ikattis` / pred `ektis`
- 2× `foton` → gold `photon` / pred `foton`
- 2× `darjae` → gold `darja` / pred `darjae`
- 1× `winskon` → gold `waskonsan` / pred `winskon`
- 1× `maslihaton` → gold `maslahathon` / pred `maslihaton`
- 1× `faujion` → gold `faujiyon` / pred `faujion`
- 1× `farayiz` → gold `faraiz` / pred `farayiz`
- 1× `par` → gold `paar` / pred `par`
- 1× `haleem` → gold `alhalim` / pred `haleem`
- 1× `depot` → gold `depo` / pred `depot`
- 1× `pop` → gold `pope` / pred `pop`
- 1× `kaafi` → gold `kaafi fee` / pred `kaafi`
- 1× `janaab` → gold `janab` / pred `janaab`
- 1× `khwaar` → gold `khoaar` / pred `khwaar`
- 1× `kuda` → gold `khuda` / pred `kuda`
- 1× `bujey` → gold `baje` / pred `bujey`
- 1× `farmate` → gold `farmaate` / pred `farmate`
- 1× `zimni` → gold `zamni` / pred `zimni`

### Top over_corrected (noisy → gold / pred)

- 6× `ke` → gold `ke` / pred `ka`
- 6× `ki` → gold `ki` / pred `ke`
- 4× `naayeb` → gold `naayeb` / pred `nayebe`
- 4× `bi` → gold `bi` / pred `bhi`
- 3× `unhon` → gold `unhon` / pred `unho`
- 3× `jin` → gold `jin` / pred `jis`
- 3× `arse` → gold `arse` / pred `arsa`
- 3× `be` → gold `be` / pred `bay`
- 3× `yujana` → gold `yujana` / pred `yajana`
- 2× `hua` → gold `hua` / pred `ho`
- 2× `ghar` → gold `ghar` / pred `ghaar`
- 2× `aasar` → gold `aasar` / pred `asar`
- 2× `un` → gold `un` / pred `in`
- 2× `unhein` → gold `unhein` / pred `unhain`
- 2× `jauhar` → gold `jauhar` / pred `johar`
- 2× `chaandi` → gold `chaandi` / pred `chandi`
- 2× `sher` → gold `sher` / pred `sheri`
- 2× `chauhattar` → gold `chauhattar` / pred `chahutar`
- 2× `yahin` → gold `yahin` / pred `yahan`
- 2× `waal` → gold `waal` / pred `wal`
- 2× `nikal` → gold `nikal` / pred `nikaal`
- 2× `aqeel` → gold `aqeel` / pred `acil`
- 2× `hararat` → gold `hararat` / pred `harrati`
- 2× `degree` → gold `degree` / pred `deegon`
- 2× `shumaari` → gold `shumaari` / pred `shumali`

### Top wrong_fix (noisy → gold / pred)

- 3× `falaahi` → gold `falahi` / pred `falaihi`
- 3× `hani` → gold `haani` / pred `haan`
- 2× `unnis` → gold `anees` / pred `unnes`
- 2× `inhen` → gold `inhein` / pred `unhein`
- 2× `hamara` → gold `humara` / pred `hamaara`
- 1× `asmano` → gold `aasmanon` / pred `is mein`
- 1× `han` → gold `hin` / pred `haan`
- 1× `paise` → gold `pesh` / pred `paas`
- 1× `kee taiyaari` → gold `tayari` / pred `taiyari`
- 1× `kee farahmi` → gold `faraahmi` / pred `farahmi`
- 1× `awaayil` → gold `avail` / pred `aawai`
- 1× `das` → gold `daas` / pred `dais`
- 1× `ter` → gold `teer` / pred `tar`
- 1× `aljamah` → gold `alajaamah` / pred `aljameh`
- 1× `guzishta` → gold `guzashta` / pred `guzashtah`
- 1× `paal` → gold `pal` / pred `paaal`
- 1× `shshm` → gold `shashum` / pred `shaam`
- 1× `fil faro` → gold `alfaroo` / pred `il faroo`
- 1× `supurde` → gold `supurd` / pred `supurdal`
- 1× `dainay` → gold `dene` / pred `daine`
- 1× `libaas` → gold `libas` / pred `libaaas`
- 1× `kamaai` → gold `kamai` / pred `kamaayi`
- 1× `jaaguzeen` → gold `jaagazen` / pred `jagazeen`
- 1× `naajaayez` → gold `najaiz` / pred `najaeyez`
- 1× `irtekaab` → gold `irtakaab` / pred `artaakab`

## Worst 25 rows (by char edits)

**dk-002712** char_edits=35 CER=0.0837 WER=0.1806 tags=- guard=ok
- noisy: `inhen do hazaar teen mein Balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talluq kakur qabeeley se hai aur un ke abao ajdaad Balochistan ke zila sob se hijrat karkay Peshawar aeye they lehaza taenati ke waqt balouch aur pshtonon ke mumkina aitraaz ko rafa karne ke liye sarkari taur par inhen Balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- gold:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur choonki un ka taalluq kakar qabile se hai aur un ke aabao ajdaad balochistan ke zila zob se hijrat karke peshawar aaye thay lihaaza tahaiynatee ke waqt baloch aur pashtunon ke mumkina aetaras ko rafaa karne ke liye sarkari taur par inhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaai gayi.`
- pred:  `unhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur cheepee un ka taalluq kakur qabliyee se hai aur un ke abaa au ajdaad balochistan ke zila sab se hijrat karke peshawar aaye thay lahza teenati ke waqt baloch aur pashtunon ke mumkina aitareez ko rafah karne ke liye sarkari taur par unhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`

**dk-001975** char_edits=29 CER=0.0673 WER=0.2029 tags=- guard=ok
- noisy: `Minhaj Welfare Foundation, tahreek Minhajul Quran ka falaahi idaarah hai, jis kee buniyaad 17 October 1989 mein rakhi gayi. Ye falaahi idaarah qudrati aafaat mein hangaami imdaadi sargarmiyon mein hissa lene ke alaawah mustaqil naueeyat ke falaahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon kee taaleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahaara jodon kee ijtemayi shadiyaan waghairah shaamil hain.`
- gold:  `minhaaj welfare foundation, tehreek minhaaj alquran ka falahi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falahi idaarah qudrati aafaat mein hungami imdaadi sargarmiyon mein hissa lene ke alawa mustaqil nauyiat ke falahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahara bachchon ki taleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahara jodon ki ijtemayee shadian waghaira shaamil hain.`
- pred:  `minhaj welfare foundation, tehreek minhaj alquran ka falaihi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falaihi idaarah qudrati aafaat mein hangaami imdai adseergamyun mein hissa lene ke alawa mustaqil naewyat ke falaihi mansooba jaat par bhi kaam karta hai, jin mein yateem aur bay sahara bachchon ki taleem aur kafalat ka mansooba aghsos ghareeb wa bay sahara jodon ki ijtemayee shadiyaan waghaira shaamil hain.`

**dk-001125** char_edits=26 CER=0.0919 WER=0.1754 tags=- guard=ok
- noisy: `jo tarikhi tafsilaat uper darj ki gai hen un ko nigah main rakh kar sure feel par ghor kiya jaye to ye baat achchi tarah samajh main aa jati he ke is surat main is qadr ikhtisar ke saath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun iktifa kiya gaya he.`
- gold:  `jo taareekhi tafsilat oopar darj ki gayi hain un ko nigaah mein rakh kar sure fail par ghor kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is surat mein is qadar akhtasaar ke sath sirf ashaab alfeel par allah taala ke azab ka zikr kar dene par kyun iktefa kiya gaya hai.`
- pred:  `jo tarike tafsilat upar darj ki gayi hain un ko nigaah mein rakh kar sure feel par ghora kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is soorat mein is qadar ikhtisar ke sath sirf ashab alifal fee par allah taala ke azab ka zikr kar dene par kyun ikhtifa kiya gaya hai.`

**dk-002918** char_edits=25 CER=0.0776 WER=0.1475 tags=- guard=ok
- noisy: `jab khitti simt dugni ho jati hai, to tawanai ki kasafat aath gina se kam hoti hai; asheaie tawanai ki kasafat is se bhi ziyada is waqt kam hoti hai jab kaayenaat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateejay mein foton ke muntashir honay ke ilawa hota hai.`
- gold:  `jab khatee simt dugni ho jati hai, to tawanai ki kasafat aath guna se kam hoti hai; ahsayayi tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phailti hai kyunke har photon ka tole mauj khainchta (surkh mantaqli ki taraf ho jata) hai, yeh phelao ke nateeje mein photon ke muntashar hone ke alawa hota hai.`
- pred:  `jab khitte simt dugni ho jati hai, to tawanai ki kasafat aath ginah se kam hoti hai; sheeaaee tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phelti hai kyunke har foton ka tole mauj khinchata (surkh muntaqali ki taraf ho jata) hai, yeh phelao ke nateeje mein foton ke muntashir hone ke alawa hota hai.`

**dk-001105** char_edits=24 CER=0.1356 WER=0.24 tags=- guard=ok
- noisy: `woh government college university lahore "philosophy and under disciplinary sidees department" mein falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- gold:  `woh government college university lahore " philosophy and inter disciplinary sidees department " mein falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- pred:  `woh government college university lahore " fasilf alaazar and under disciplinary sidesh department " mein falsafa e mazhab, classik aur moond muslim philosophy ki professor hain.`

**dk-000658** char_edits=23 CER=0.0459 WER=0.1398 tags=- guard=ok
- noisy: `band road ke rihaishi Habib Ullah aur Mohammad Akram ne bataya ke hamare ghar ke qareeb raat hote hi Plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki ham sab ko khaansi, damma aur jild kee beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain ham ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- gold:  `band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalna shuroo ho jata hai jis se saans lena bhi dobhar hota hai jabke hum sab ko khansi, dama aur jild ki beemariyan - la haq hain, unho ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gaisein nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwasten den ke aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- pred:  `ban band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalan shuroo ho jata hai jis se saans lena bhi doobhar hota hai jabke hum sab ko khaansi, damma aur jild ki beemariyan - - la haq hain, unhon ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badao daar gas nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwastein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na ho.`

**dk-000898** char_edits=23 CER=0.1186 WER=0.2432 tags=- guard=ok
- noisy: `jigar ki is istaqlabi faaliyat ki wajah se is ko bahut se androoni aur bairooni keemiyai marakkabaat se waasta padta hai jo agar aetdaal se hat jayein to imraziyaat-e-jigar ka sabab bante hain.`
- gold:  `jigar ki is istaqlabi faaliyat ki wajah se is ko bohat se andruni aur berooni kimiyayi markabaat se waastah parta hai jo agar aetadaal se hat jayen to imraziyaat - - e jigar ka sabab bante hain.`
- pred:  `jigar ki is asthlaqeeb faliyat ki wajah se is ko bohat se andruni aur barboni qaimiyaa marakkabaat se waastah padahta hai jo agar aitdaal se haath jayen to imraaziyaat - - e jigar ka sabab bante hain.`

**dk-003149** char_edits=22 CER=0.1058 WER=0.1579 tags=- guard=ok
- noisy: `sadr rother ford ne is qanun ko veto kar diya laiking is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanun tashkil de diya gaya.`
- gold:  `sadar radr ford ne is qanoon ko veto kar diya lekin is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanoon tashkeel de diya gaya.`
- pred:  `sadar rourthar ford ne is qanoon ko warno kar diya laling is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muehde (jungstah nishtar tha) ki jagah aik naya qanoon tashkeel de diya gaya.`

**dk-002305** char_edits=21 CER=0.0942 WER=0.5366 tags=- guard=ok
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- pred:  `65 is dauraan mein sikhon ko kadhi azmaaishon se guzarana paida, un ke - pur ameen mazaaheron aur bay gunaah zayedarin par laythiyaan barsey gayin, hawala zindan kiya gaya aur un ki bohat si ibadat gaahon par hamle bhi kiye gaye.`

**dk-002425** char_edits=21 CER=0.1071 WER=0.3939 tags=- guard=ok
- noisy: `sunn 2007 mein unhon ne Ladli luxmi Yujana, kannyadaan Yujana aur bachhiyon ko paida hotay hi qatal kardainay se bachao ke liye zanani suraksha Yujana jaisay mansoobay riyasat mein muta-arif kiye.`
- gold:  `san 2007 mein unhon ne ladli lakshmi yujana, kannyadaan yujana aur bachchiyon ko paida hote hi qatl kardainay se bachao ke liye zanani suraksha yujana jaise mansoobe riyasat mein - mat aarif kiye.`
- pred:  `sun 2007 mein unhon ne ladli luxmi yajana, kandidan yajana aur bachhiyon ko paida hote hi qatl kar dainay se bachao ke liye zanani suraksha yajana jaise mansoob riyasat mein mata - arif kiye.`

**dk-002739** char_edits=20 CER=0.3636 WER=0.4 tags=- guard=ok
- noisy: `ye doori jadaul ke group halogen se taalluq rakhta hai.`
- gold:  `yeh doori jadol ke group halogen se taalluq rakhta hai.`
- pred:  `yeh doori jadal alaihi ish. se taalluq rakhta hai.`

**dk-003365** char_edits=20 CER=0.2299 WER=0.4375 tags=- guard=ok
- noisy: `chauthe baab mein aulaad ameerul-momineen Ali bin Abi Talib Alaihis salaam ka zikr hai.`
- gold:  `chothay baab mein aulaad - ameer almomeneen ali bin abi talib alaihi islam ka zikr hai.`
- pred:  `cathey baab mein aulaad - ameer - - al momineen ali bin abi talib al sali ka zikr hai.`

**dk-003929** char_edits=20 CER=0.1754 WER=0.25 tags=- guard=ok
- noisy: `main kisi aise shakhs ke saath muzakraat pasand nahi karta ho apne bhadde aur phate purane libas par sharminda ho.`
- gold:  `mein kisi aise shakhs ke sath mazakarat pasand nahi karta ho apne bhadde aur pahtay purane libas par sharminda ho.`
- pred:  `mein kisi aise shakhs ke sath mazakraat pasand nahi karta ho apne bheed aur faate pauran lebas par sharminda ho.`

**dk-002088** char_edits=19 CER=0.1067 WER=0.1622 tags=- guard=ok
- noisy: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jany laga jo 25 November 1845 se 31 May 1930 tak baqaidagi se wusool kiya gaya.`
- gold:  `pul ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baaqaidgy se wasool kiya gaya.`
- pred:  `peelay ke afteekat ke baad teen roz tak is par se guzaar muft tha lekin is ke baad mahsol wasool kiya jane laga jo 25 november 1845 se 31 may 1930 tak baqaidaagi se wasool kiya gaya.`

**dk-002881** char_edits=19 CER=0.1712 WER=0.2222 tags=- guard=ok
- noisy: `doosri taraf Mahmood Ghaznavi ke do hamlon mein Multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- gold:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sehwan tak phaili khiramathah hukumat khatam ho gayi.`
- pred:  `doosri taraf mahmood ghaznavi ke do hamaalon mein multan se siyon tak phelayi qaraamta hukumat khatam ho gayi.`

**dk-003586** char_edits=19 CER=0.0633 WER=0.2 tags=- guard=ok
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- pred:  `aur afal hasna mein log us ka naqshe qadam par chalte hain isi maana ki taraf ashrah karte huye ali bin abi talib ne farmaya ke ulema tha qayamat baaqai raheen ge agarcha un ki shakhsiyat is duniya se fana ho jati hain lekin un ke asar logon ke dilon par baqi rahte hain hibr ki jama ahbaar aati hai.`

**dk-003177** char_edits=17 CER=0.1133 WER=0.3462 tags=- guard=ok
- noisy: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata he jabke satah par darjae hararat andazan 5000 degree centi grade rehta he.`
- gold:  `badalon ke balayi sire par darja hararat manfi 218 degree tak pahunch jata hai jabke satah par darja hararat andaza 5000 degree centi grade rahta hai.`
- pred:  `badalon ke balai sir par darjae harrati manfi 218 deegon tak pahunch jata hai jabke satah par darjae harrati andazan 5000 deegon centi grade rahta hai.`

**dk-000473** char_edits=16 CER=0.5333 WER=0.6667 tags=- guard=ok
- noisy: `simtiya (tabi'iyyat o hindsa)`
- gold:  `samate (' tabiee at wa hindsa)`
- pred:  `simtiya (tabbi'iyyat wa hindsa)`

**dk-000476** char_edits=16 CER=0.051 WER=0.1765 tags=- guard=ok
- noisy: `us ko bulandiyon tak pahunchane mein us kee maujoodah body ne bada aham kirdaar ada kiya hai is mein sadar Kaleem Shamim secretary Raja Javed Finance secretary Ishteyaq Ahmad Azad senior naayeb sadar Imran Akbar naayeb sadar Mohammad Imran Mirza naayeb sadar Amir Zamaan Malik naayeb sadar Shakeel Ahmad Shaamil hain.`
- gold:  `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kaleem shamim secretary raja javed finance secretary ishteyaq ahmad azad senior naayeb sadar imran akbar naayeb sadar mohammad imran mirza naayeb sadar amir zaman mulk naayeb sadar shakeel ahmad shaamil hain.`
- pred:  `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kalaam shamim secretary raj javed finance secretary ishteq ahmad azad senior nayebe sadar imran akbar nayebe sadar mohammad imran mirza nayebe sadar ameer zamana mulk nayebe sadar shakeel ahmad shaamil hain.`

**dk-001144** char_edits=16 CER=0.0874 WER=0.2286 tags=- guard=ok
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- pred:  `muraqqid par daarbar 1330 mein taameer kiya gaya jo marabah naama hai aur is ke bulandi 30 footi hai, wast mein aik buland gumbad hai jis par sabz kashi kaar mazayyan kaam kiya gaya hai.`

**dk-002601** char_edits=16 CER=0.0769 WER=0.25 tags=- guard=ok
- noisy: `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jaame meena, gul o bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jagti, rawan dawan zindagi ki thos haqiqaton se naburad aazma he.`
- gold:  `pakistani ghazal aik taweel irtiqai safar tai karne ke baad aaj jaam meena, gul wa bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jaagte, rawan dawan zindagi ki thos haqeeqaton se nabard aazma hai.`
- pred:  `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jama meena, gul wa bulbul aur mahboob ke farzi tasavwrot se nikaal kar jeeti jagti, rawan davan zindagi ki those haqeeqaton se naburad azma hai.`

**dk-002860** char_edits=16 CER=0.0615 WER=0.22 tags=- guard=ok
- noisy: `is terah muslim bin Aqeel ko girftaar karne ke liye Abdul Allah bin Ziyad ki sipahh ney Hani ke ghar par chhapa mara magar muslim bin Aqeel ko na paske aur Hani ko girftar karkay lejane ke baad naam nihaad adalati karwai ke baad hani ko qatal kar diya gaya.`
- gold:  `is tarah muslim bin aqeel ko giraftaar karne ke liye abdul allah bin ziyad ki sipah ne haani ke ghar par chhapa maara magar muslim bin aqeel ko na paske aur haani ko giraftaar karke lejane ke baad naam nihaad adalati karwai ke baad haani ko qatl kar diya gaya.`
- pred:  `is tarah muslim bin acil ko giraftaar karne ke liye abdul allah bin ziyad ki sapeh ne haan ke ghaar par chhupa maara magar muslim bin acil ko na paske aur haan ko giraftaar karke lejaney ke baad naam nihad adalati karway ke baad haan ko qatl kar diya gaya.`

**dk-000282** char_edits=15 CER=0.0467 WER=0.1159 tags=- guard=ok
- noisy: `jis ke ba-as insaan apne nafs par qabu paa leta hai aur Khuda ke hukum kee izzat aur azmat us ke dil mein aisi jaaguzeen ho jaati hai ki koi jazba is par ghalib nahin aata aur ye zaahir hai ki ek Musalman Kuda ke hukum kee wajah se haraam naajaayez aur gandi aadatein chhod de ga aur un ke irtekaab kee kabhi jurrat na kare ga.`
- gold:  `jis ke - ba as insaan apne nafs par qabu paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaagazen ho jati hai ke koi jazba is par ghalib nahi aata aur yeh zaahir hai ke aik musalman khuda ke hukum ki wajah se haram najaiz aur gandi aadatein chhod de ga aur un ke irtakaab ki kabhi jurat na kare ga.`
- pred:  `jis ka - ba as insaan apne nafs par qub paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jagazeen ho jati hai ke koi jazba is par galibi nahi aata aur yeh zaahir hai ke aik musalman kuda ke hukum ki wajah se haram najaeyez aur gandi aadatein chhod de ga aur un ke artaakab ki kabhi juraat na kare ga.`

**dk-001325** char_edits=15 CER=0.0473 WER=0.0833 tags=- guard=ok
- noisy: `web safhaat per talaash wale box aam taur per saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawaal mein dakhil karne ki ijazat di jaati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya ziyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- gold:  `web safhaat par talaash waale books aam taur par saarfeen ko web talaash ke engine server side screept mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka ddaita bees in andrajat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- pred:  `web safhaat par talaash waale box aam taur par saarfeen ko web talaash ke engine server side script mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka data base in inderaajaat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`

**dk-001607** char_edits=15 CER=0.1456 WER=0.3158 tags=- guard=ok
- noisy: `Abdul Hameed Adam ki ghazal mein rawaani suroor wa masti aur husn wa ishq ki latafat buniyaadi unsur hai.`
- gold:  `abdul hameed adm ki ghazal mein rawani server wa masti aur hasan wa ishq ki lataafat bunyadi ansar hai.`
- pred:  `abdul almehad adam ki ghazal mein rawaani suroor wa masti aur hasan wa ishq ki latafat bunyadi unsur hai.`

## vs rules: 163 rows better, 128 rows worse, 103 equal

### Largest regressions vs rules (top 25)

**dk-001105** +19 char edits
- noisy: `woh government college university lahore "philosophy and under disciplinary sidees department" mein falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- gold:  `woh government college university lahore " philosophy and inter disciplinary sidees department " mein falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- rules: `woh government college university lahore "philosophy and under disciplinary sidees department" main falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- guarded: `woh government college university lahore " fasilf alaazar and under disciplinary sidesh department " mein falsafa e mazhab, classik aur moond muslim philosophy ki professor hain.`

**dk-002739** +17 char edits
- noisy: `ye doori jadaul ke group halogen se taalluq rakhta hai.`
- gold:  `yeh doori jadol ke group halogen se taalluq rakhta hai.`
- rules: `yeh doori jadaul ke group halogen se taaluq rakhta hai.`
- guarded: `yeh doori jadal alaihi ish. se taalluq rakhta hai.`

**dk-000476** +13 char edits
- noisy: `us ko bulandiyon tak pahunchane mein us kee maujoodah body ne bada aham kirdaar ada kiya hai is mein sadar Kaleem Shamim secretary Raja Javed Finance secretary Ishteyaq Ahmad Azad senior naayeb sadar Imran Akbar naayeb sadar Mohammad Imran Mirza naayeb sadar Amir Zamaan Malik naayeb sadar Shakeel Ahmad Shaamil hain.`
- gold:  `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kaleem shamim secretary raja javed finance secretary ishteyaq ahmad azad senior naayeb sadar imran akbar naayeb sadar mohammad imran mirza naayeb sadar amir zaman mulk naayeb sadar shakeel ahmad shaamil hain.`
- rules: `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kaleem shamim secretary raja javed finance secretary ishteyaq ahmad azad senior naayeb sadar imran akbar naayeb sadar mohammad imran mirza naayeb sadar amir zamaan malik naayeb sadar shakeel ahmad shaamil hain.`
- guarded: `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kalaam shamim secretary raj javed finance secretary ishteq ahmad azad senior nayebe sadar imran akbar nayebe sadar mohammad imran mirza nayebe sadar ameer zamana mulk nayebe sadar shakeel ahmad shaamil hain.`

**dk-002088** +12 char edits
- noisy: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jany laga jo 25 November 1845 se 31 May 1930 tak baqaidagi se wusool kiya gaya.`
- gold:  `pul ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baaqaidgy se wasool kiya gaya.`
- rules: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jane laga jo 25 november 1845 se 31 may 1930 tak baqaidagi se wusool kiya gaya.`
- guarded: `peelay ke afteekat ke baad teen roz tak is par se guzaar muft tha lekin is ke baad mahsol wasool kiya jane laga jo 25 november 1845 se 31 may 1930 tak baqaidaagi se wasool kiya gaya.`

**dk-002510** +12 char edits
- noisy: `inqalabaat tabiyaa ke munazir jameela hain.`
- gold:  `inqalabat tabiyaa ke manazir jameela hain.`
- rules: `inqalabaat tabiyaa ke munazir jameela hain.`
- guarded: `inqilbaat tabeeyaat ke munaqar jamaila hain.`

**dk-002885** +12 char edits
- noisy: `Keni Sogimori kee taraf se tashkeel diya gaya, ye sab se pahle video games pokemon red aur blue aur in kee tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, Spenof unwaanaat aur saath saath harkat pazeeree ke muwaafiqat mein shaya hua.`
- gold:  `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein franchise ke mukhtalif saman, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- rules: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- guarded: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tartebon mein shaya hua aur baad mein frenchise ke mukhtalif saman, spenof anwaaataat aur sath sath harkat payazi ke maafqat mein shaya hua.`

**dk-003177** +12 char edits
- noisy: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata he jabke satah par darjae hararat andazan 5000 degree centi grade rehta he.`
- gold:  `badalon ke balayi sire par darja hararat manfi 218 degree tak pahunch jata hai jabke satah par darja hararat andaza 5000 degree centi grade rahta hai.`
- rules: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata hai jabke satah par darjae hararat andazan 5000 degree centi grade rehta hai.`
- guarded: `badalon ke balai sir par darjae harrati manfi 218 deegon tak pahunch jata hai jabke satah par darjae harrati andazan 5000 deegon centi grade rahta hai.`

**dk-003929** +12 char edits
- noisy: `main kisi aise shakhs ke saath muzakraat pasand nahi karta ho apne bhadde aur phate purane libas par sharminda ho.`
- gold:  `mein kisi aise shakhs ke sath mazakarat pasand nahi karta ho apne bhadde aur pahtay purane libas par sharminda ho.`
- rules: `main kisi aise shakhs ke sath muzakraat pasand nahi karta ho apne bhadde aur phate purane libas par sharminda ho.`
- guarded: `mein kisi aise shakhs ke sath mazakraat pasand nahi karta ho apne bheed aur faate pauran lebas par sharminda ho.`

**dk-001814** +10 char edits
- noisy: `jo bahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- gold:  `jo baahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- rules: `jo bahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- guarded: `jo bahar waadi mein mauseeqar hai aur galiban yahan se mitti ki yeh teh jamaayi gayi hogi.`

**dk-002120** +9 char edits
- noisy: `jarwislew heroski aik check kemiadan aur mujid the un ka shoba peelurelugraphi tha.`
- gold:  `jarwislew heroski aik check kemiadan aur mujid thay un ka shoba peelurelugraphi tha.`
- rules: `jarwislew heroski aik check kemiadan aur mujid the un ka shoba peelurelugraphi tha.`
- guarded: `jarwislew heroski aik check khamidan aur mujeeb thay un ka shoba peelerugraphe thi.`

**dk-001695** +8 char edits
- noisy: `alhidaya ki sharah aur taaleeq ki`
- gold:  `alhadaya ki sharah aur taaleeq ki`
- rules: `alhidaya ki sharah aur taaleeq ki`
- guarded: `alhidaya ki sharah aur talighat ki`

**dk-003122** +8 char edits
- noisy: `illa ye ke wo apni ghair haaziri kee maaqool wajah bayan kare`
- gold:  `illa yeh ke woh apni ghair haazree ki maaqool wajah bayan kare`
- rules: `illa yeh ke woh apni ghair haaziri ki maaqool wajah bayan kare`
- guarded: `illahi yeh ke woh apni ghari hazee ri ke maqool wajah bayan kare`

**dk-003149** +8 char edits
- noisy: `sadr rother ford ne is qanun ko veto kar diya laiking is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanun tashkil de diya gaya.`
- gold:  `sadar radr ford ne is qanoon ko veto kar diya lekin is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanoon tashkeel de diya gaya.`
- rules: `sadr rother ford ne is qanun ko veto kar diya laiking is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanun tashkil de diya gaya.`
- guarded: `sadar rourthar ford ne is qanoon ko warno kar diya laling is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muehde (jungstah nishtar tha) ki jagah aik naya qanoon tashkeel de diya gaya.`

**dk-003688** +8 char edits
- noisy: `aakhri mardum shumaari 2011 mein hui thi aur agli mardun shumaari 2021 mein hogi.`
- gold:  `aakhri mardum shumaari 2011 mein hui thi aur agli mardum shumaari 2021 mein hogi.`
- rules: `aakhri mardum shumaari 2011 mein hui thi aur agli mardun shumaari 2021 mein hogi.`
- guarded: `aakhri mardoom shumali 2011 mein hui thi aur agle mardoom shumali 2021 mein hogi.`

**dk-001589** +7 char edits
- noisy: `ginti mein ise aik hazaar saat sau chauhattar ya satrah sau chauhattar bola jaata hai.`
- gold:  `ginti mein ise aik hazaar saat sau chauhattar ya satrah sau chauhattar bola jata hai.`
- rules: `ginti mein ise aik hazaar saat sau chauhattar ya satrah sau chauhattar bola jaata hai.`
- guarded: `ginti mein ise aik hazaar saat sau chahutar ya satrah sau chahutar bola jata hai.`

**dk-002919** +7 char edits
- noisy: `yahin se rashi nikla hai, jis ka matlab' dikhane ka sabab' hai.`
- gold:  `yahin se rishi nikla hai, jis ka matlab ' dekhanay ka sabab ' hai.`
- rules: `yahin se rashi nikla hai, jis ka matlab' dikhane ka sabab' hai.`
- guarded: `yahan se rashi nikalah hai, jis ka ' matlab dikhane ka sabab hai.`

**dk-003070** +7 char edits
- noisy: `bacha ginnay ko jo baithy to boorha ho jaye`
- gold:  `bacha ginnay ko jo baithe to boodha ho jaye`
- rules: `bacha ginnay ko jo baithe to boorha ho jaye`
- guarded: `baacha gayin ko jo baithy to boorha ho jaye`

**dk-003196** +7 char edits
- noisy: `waterlow, new hampshire`
- gold:  `waterloo, new hampshire`
- rules: `waterlow, new hampshire`
- guarded: `walow, new hamishah`

**dk-003408** +7 char edits
- noisy: `dum daar saiyare`
- gold:  `dam daar sayyare`
- rules: `dum daar saiyare`
- guarded: `dukan saiyare`

**dk-003423** +7 char edits
- noisy: `is sher mein umar ki tawalat ke liye mubalgha istemaal kiya gaya hai jo dar haqeeqat naamumkin hai.`
- gold:  `is sher mein umar ki tawalat ke liye mubalgha istemaal kiya gaya hai jo dar haqeeqat namumkin hai.`
- rules: `is sher mein umar ki tawalat ke liye mubalgha istemaal kiya gaya hai jo dar haqeeqat naamumkin hai.`
- guarded: `is sheri mein umar ki tawalat ke liye mubalgha istemaal kiya gaya hai jo daar haqeeqat namoomekhaa hai.`

**dk-000244** +6 char edits
- noisy: `garzeen Gilgit Baltistan mein khwaar zabaan wa saqaafat kee awwaleen kitaab hai.`
- gold:  `garzeen gilgit baltistan mein khoaar zabaan wa saqafat ki awwaleen kitaab hai.`
- rules: `garzeen gilgit baltistan mein khwaar zabaan wa saqaafat ki awwaleen kitaab hai.`
- guarded: `garzain gilgit baltistan mein khwaar zabaan wa saqafat ki aulain kitaab hai.`

**dk-001028** +6 char edits
- noisy: `athwin sadi eiswi ke chand girhano ki fehrist`
- gold:  `aathwein sadi eiswi ke chaand girhano ki fehrist`
- rules: `athwin sadi eiswi ke chand girhano ki fehrist`
- guarded: `itman sadi eiswi ke chaand girhano ki fehrist`

**dk-001144** +6 char edits
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- rules: `muraqqid par darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- guarded: `muraqqid par daarbar 1330 mein taameer kiya gaya jo marabah naama hai aur is ke bulandi 30 footi hai, wast mein aik buland gumbad hai jis par sabz kashi kaar mazayyan kaam kiya gaya hai.`

**dk-001373** +6 char edits
- noisy: `talmeeh ke istemaal se sher ke maanon mein wusat aur husn paida hota hai.`
- gold:  `talmeeh ke istemaal se sher ke manon mein wusat aur hasan paida hota hai.`
- rules: `talmeeh ke istemaal se sher ke maanon mein wusat aur husn paida hota hai.`
- guarded: `talveh ke istemaal se sheri ke mamonain mein wusta aur hasan paida hota hai.`

**dk-002532** +6 char edits
- noisy: `krownensha (tehran)`
- gold:  `krownensha (tehran)`
- rules: `krownensha (tehran)`
- guarded: `corinnshah (tehran)`
