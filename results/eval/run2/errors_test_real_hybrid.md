# Errors: test_real / hybrid

- rows: 394 · CER 0.0554 · WER 0.1676
- rows with any word error: 308
- share of all char edits from the worst 10 rows: **12.9%**; from the worst 10% (39 rows): **36.3%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 0 | 0.0% |
| added_words | 0 | 0.0% |
| rewrite | 1 | 0.2% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 368 | 367 | 0 | 0 | 1 |
| over_corrected | 302 | 299 | 0 | 3 | 0 |
| wrong_fix | 244 | 244 | 0 | 0 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 24× `ek` → gold `aik` / pred `ek`
- 20× `ki` → gold `ke` / pred `ki`
- 8× `the` → gold `thay` / pred `the`
- 5× `they` → gold `thay` / pred `they`
- 4× `ban` → gold `bin` / pred `ban`
- 3× `jang` → gold `jung` / pred `jang`
- 3× `main` → gold `mein` / pred `main`
- 3× `star` → gold `stor` / pred `star`
- 2× `thee` → gold `thi` / pred `thee`
- 2× `wale` → gold `waale` / pred `wale`
- 2× `maqam` → gold `muqaam` / pred `maqam`
- 2× `hasil` → gold `haasil` / pred `hasil`
- 2× `farwari` → gold `february` / pred `farwari`
- 2× `bemari` → gold `beemari` / pred `bemari`
- 2× `zat` → gold `zaat` / pred `zat`
- 2× `pur` → gold `par` / pred `pur`
- 2× `tamam` → gold `tamaam` / pred `tamam`
- 2× `chote` → gold `chhote` / pred `chote`
- 2× `sehne` → gold `sahan` / pred `sehne`
- 2× `wali` → gold `walii` / pred `wali`
- 2× `hue` → gold `huye` / pred `hue`
- 2× `qatal` → gold `qatl` / pred `qatal`
- 2× `ektis` → gold `ikattis` / pred `ektis`
- 2× `foton` → gold `photon` / pred `foton`
- 2× `hamara` → gold `humara` / pred `hamara`

### Top over_corrected (noisy → gold / pred)

- 6× `huye` → gold `huye` / pred `hue`
- 4× `naayeb` → gold `naayeb` / pred `nayebe`
- 4× `bi` → gold `bi` / pred `bhi`
- 3× `main` → gold `main` / pred `mein`
- 3× `unhon` → gold `unhon` / pred `unho`
- 3× `jin` → gold `jin` / pred `jis`
- 3× `yujana` → gold `yujana` / pred `yajana`
- 3× `kiya` → gold `kiya` / pred `kya`
- 3× `abi` → gold `abi` / pred `abhi`
- 2× `raah` → gold `raah` / pred `raha`
- 2× `aasar` → gold `aasar` / pred `asar`
- 2× `un` → gold `un` / pred `in`
- 2× `jauhar` → gold `jauhar` / pred `johar`
- 2× `mein` → gold `mein` / pred `main`
- 2× `chaandi` → gold `chaandi` / pred `chandi`
- 2× `sher` → gold `sher` / pred `sheri`
- 2× `chauhattar` → gold `chauhattar` / pred `chahutar`
- 2× `yahin` → gold `yahin` / pred `yahan`
- 2× `waal` → gold `waal` / pred `wal`
- 2× `hararat` → gold `hararat` / pred `harrati`
- 2× `baqi` → gold `baqi` / pred `baaqi`
- 2× `shumaari` → gold `shumaari` / pred `shumali`
- 1× `apnaane` → gold `apnaane` / pred `apnane`
- 1× `khemon` → gold `khemon` / pred `khaimon`
- 1× `bilaakhir` → gold `bilaakhir` / pred `balakhar`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 3× `talluq` → gold `taalluq` / pred `taaluq`
- 3× `falaahi` → gold `falahi` / pred `falaihi`
- 3× `hani` → gold `haani` / pred `haan`
- 2× `nai` → gold `nayi` / pred `nahi`
- 2× `he` → gold `hai` / pred `hi`
- 2× `baare` → gold `baray` / pred `bare`
- 2× `unnis` → gold `anees` / pred `unnes`
- 2× `inhen` → gold `inhein` / pred `unhein`
- 2× `karkay` → gold `karke` / pred `kar ke`
- 1× `han` → gold `hin` / pred `haan`
- 1× `kee taiyaari` → gold `tayari` / pred `taiyari`
- 1× `kee farahmi` → gold `faraahmi` / pred `farahmi`
- 1× `awaayil` → gold `avail` / pred `aawai`
- 1× `das` → gold `daas` / pred `dais`
- 1× `ter` → gold `teer` / pred `tar`
- 1× `aljamah` → gold `alajaamah` / pred `aljameh`
- 1× `paal` → gold `pal` / pred `paaal`
- 1× `shshm` → gold `shashum` / pred `shaam`
- 1× `fil faro` → gold `alfaroo` / pred `il faroo`
- 1× `supurde` → gold `supurd` / pred `supurdal`
- 1× `dainay` → gold `dene` / pred `daine`
- 1× `libaas` → gold `libas` / pred `libaaas`
- 1× `kamaai` → gold `kamai` / pred `kamaayi`
- 1× `jaaguzeen` → gold `jaagazen` / pred `jagazeen`

## Worst 25 rows (by char edits)

**dk-002712** char_edits=37 CER=0.0885 WER=0.2361 tags=-
- noisy: `inhen do hazaar teen mein Balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talluq kakur qabeeley se hai aur un ke abao ajdaad Balochistan ke zila sob se hijrat karkay Peshawar aeye they lehaza taenati ke waqt balouch aur pshtonon ke mumkina aitraaz ko rafa karne ke liye sarkari taur par inhen Balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- gold:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur choonki un ka taalluq kakar qabile se hai aur un ke aabao ajdaad balochistan ke zila zob se hijrat karke peshawar aaye thay lihaaza tahaiynatee ke waqt baloch aur pashtunon ke mumkina aetaras ko rafaa karne ke liye sarkari taur par inhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaai gayi.`
- pred:  `unhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka taaluq kakur qabliyee se hai aur un ke abaa au ajdaad balochistan ke zila sab se hijrat kar ke peshawar aaye they lahza teenati ke waqt baloch aur pashtunon ke mumkina aitareez ko rafah karne ke liye sarkari taur par unhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- llm:   `unhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur cheepee un ka taalluq kakur qabliyee se hai aur un ke abaa au ajdaad balochistan ke zila sab se hijrat karke peshawar aaye thay lahza teenati ke waqt baloch aur pashtunon ke mumkina aitareez ko rafah karne ke liye sarkari taur par unhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`

**dk-002305** char_edits=26 CER=0.1166 WER=0.3171 tags=-
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- pred:  `65 is dauraan mein sikhon ko kadhi azmaaishon se guzarana pada, un ke pur-ameen mazaaheron aur be gunaah zayedarin par laythiyaan barsey gayin, hawala zindan kiya gaya aur un ki bohat se ibadat gaahon par hamle bhi kiye gaye.`
- llm:   `65 is dauraan mein sikhon ko kadhi azmaaishon se guzarana paida, un ke - pur ameen mazaaheron aur bay gunaah zayedarin par laythiyaan barsey gayin, hawala zindan kiya gaya aur un ki bohat si ibadat gaahon par hamle bhi kiye gaye.`

**dk-002918** char_edits=26 CER=0.0807 WER=0.1639 tags=-
- noisy: `jab khitti simt dugni ho jati hai, to tawanai ki kasafat aath gina se kam hoti hai; asheaie tawanai ki kasafat is se bhi ziyada is waqt kam hoti hai jab kaayenaat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateejay mein foton ke muntashir honay ke ilawa hota hai.`
- gold:  `jab khatee simt dugni ho jati hai, to tawanai ki kasafat aath guna se kam hoti hai; ahsayayi tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phailti hai kyunke har photon ka tole mauj khainchta (surkh mantaqli ki taraf ho jata) hai, yeh phelao ke nateeje mein photon ke muntashar hone ke alawa hota hai.`
- pred:  `jab khitte simt dugni ho jati hai, to tawanai ki kasafat aath ginah se kam hoti hai; sheeaaee tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phelti hai kyunke har foton ka tole mauj khinchata (surkh muntaqali ki taraf ho jata) hai, yeh phelao ke nateeje mein foton ke muntashir hone ke ilawa hota hai.`
- llm:   `jab khitte simt dugni ho jati hai, to tawanai ki kasafat aath ginah se kam hoti hai; sheeaaee tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phelti hai kyunke har foton ka tole mauj khinchata (surkh muntaqali ki taraf ho jata) hai, yeh phelao ke nateeje mein foton ke muntashir hone ke alawa hota hai.`

**dk-001975** char_edits=25 CER=0.058 WER=0.1739 tags=-
- noisy: `Minhaj Welfare Foundation, tahreek Minhajul Quran ka falaahi idaarah hai, jis kee buniyaad 17 October 1989 mein rakhi gayi. Ye falaahi idaarah qudrati aafaat mein hangaami imdaadi sargarmiyon mein hissa lene ke alaawah mustaqil naueeyat ke falaahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon kee taaleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahaara jodon kee ijtemayi shadiyaan waghairah shaamil hain.`
- gold:  `minhaaj welfare foundation, tehreek minhaaj alquran ka falahi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falahi idaarah qudrati aafaat mein hungami imdaadi sargarmiyon mein hissa lene ke alawa mustaqil nauyiat ke falahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahara bachchon ki taleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahara jodon ki ijtemayee shadian waghaira shaamil hain.`
- pred:  `minhaj welfare foundation, tehreek minhaj alquran ka falaihi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falaihi idaarah qudrati aafaat mein hangaami imdai adseergamyun mein hissa lene ke alawa mustaqil naewyat ke falaihi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahara bachchon ki taleem aur kafalat ka mansooba aghsos ghareeb wa be sahara jodon ki ijtemayee shadiyaan waghaira shaamil hain.`
- llm:   `minhaj welfare foundation, tehreek minhaj alquran ka falaihi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falaihi idaarah qudrati aafaat mein hangaami imdai adseergamyun mein hissa lene ke alawa mustaqil naewyat ke falaihi mansooba jaat par bhi kaam karta hai, jin mein yateem aur bay sahara bachchon ki taleem aur kafalat ka mansooba aghsos ghareeb wa bay sahara jodon ki ijtemayee shadiyaan waghaira shaamil hain.`

**dk-001325** char_edits=22 CER=0.0694 WER=0.15 tags=-
- noisy: `web safhaat per talaash wale box aam taur per saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawaal mein dakhil karne ki ijazat di jaati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya ziyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- gold:  `web safhaat par talaash waale books aam taur par saarfeen ko web talaash ke engine server side screept mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka ddaita bees in andrajat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- pred:  `web safhaat par talaash wale box aam taur par saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawal mein daakhil karne ki ijazat di jati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- llm:   `web safhaat par talaash waale box aam taur par saarfeen ko web talaash ke engine server side script mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka data base in inderaajaat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`

**dk-003586** char_edits=22 CER=0.0733 WER=0.2833 tags=-
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- pred:  `aur afal hasna mein log us ke naqshe qadam par chalte hain isi maana ki taraf ashrah karte hue ali ibne abhi talib ne farmaya ke ulama tha qayamat baaqi rahen ge agarche un ki shakhsiyat is duniya se fana ho jati hain lekin un ke asar logon ke dilon par baaqi rahte hain hibr ki jama ahbaar aati hai.`
- llm:   `aur afal hasna mein log us ka naqshe qadam par chalte hain isi maana ki taraf ashrah karte huye ali bin abi talib ne farmaya ke ulema tha qayamat baaqai raheen ge agarcha un ki shakhsiyat is duniya se fana ho jati hain lekin un ke asar logon ke dilon par baqi rahte hain hibr ki jama ahbaar aati hai.`

**dk-000282** char_edits=21 CER=0.0654 WER=0.1739 tags=-
- noisy: `jis ke ba-as insaan apne nafs par qabu paa leta hai aur Khuda ke hukum kee izzat aur azmat us ke dil mein aisi jaaguzeen ho jaati hai ki koi jazba is par ghalib nahin aata aur ye zaahir hai ki ek Musalman Kuda ke hukum kee wajah se haraam naajaayez aur gandi aadatein chhod de ga aur un ke irtekaab kee kabhi jurrat na kare ga.`
- gold:  `jis ke - ba as insaan apne nafs par qabu paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaagazen ho jati hai ke koi jazba is par ghalib nahi aata aur yeh zaahir hai ke aik musalman khuda ke hukum ki wajah se haram najaiz aur gandi aadatein chhod de ga aur un ke irtakaab ki kabhi jurat na kare ga.`
- pred:  `jis ke ba-as insaan apne nafs par qabu paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jagazeen ho jati hai ki koi jazba is par galibi nahi aata aur yeh zaahir hai ki ek musalman kuda ke hukum ki wajah se haram najaeyez aur gandi aadatein chhod de ga aur un ke artaakab ki kabhi jurrat na kare ga.`
- llm:   `jis ka - ba as insaan apne nafs par qub paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jagazeen ho jati hai ke koi jazba is par galibi nahi aata aur yeh zaahir hai ke aik musalman kuda ke hukum ki wajah se haram najaeyez aur gandi aadatein chhod de ga aur un ke artaakab ki kabhi juraat na kare ga.`

**dk-002425** char_edits=21 CER=0.1071 WER=0.3636 tags=-
- noisy: `sunn 2007 mein unhon ne Ladli luxmi Yujana, kannyadaan Yujana aur bachhiyon ko paida hotay hi qatal kardainay se bachao ke liye zanani suraksha Yujana jaisay mansoobay riyasat mein muta-arif kiye.`
- gold:  `san 2007 mein unhon ne ladli lakshmi yujana, kannyadaan yujana aur bachchiyon ko paida hote hi qatl kardainay se bachao ke liye zanani suraksha yujana jaise mansoobe riyasat mein - mat aarif kiye.`
- pred:  `sun 2007 mein unhon ne ladli luxmi yajana, kandidan yajana aur bachiyon ko paida hote hi qatal kardainay se bachao ke liye zanani suraksha yajana jaise mansoob riyasat mein mata-arif kiye.`
- llm:   `sun 2007 mein unhon ne ladli luxmi yajana, kandidan yajana aur bachhiyon ko paida hote hi qatl kar dainay se bachao ke liye zanani suraksha yajana jaise mansoob riyasat mein mata - arif kiye.`

**dk-000658** char_edits=20 CER=0.0399 WER=0.1613 tags=-
- noisy: `band road ke rihaishi Habib Ullah aur Mohammad Akram ne bataya ke hamare ghar ke qareeb raat hote hi Plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki ham sab ko khaansi, damma aur jild kee beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain ham ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- gold:  `band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalna shuroo ho jata hai jis se saans lena bhi dobhar hota hai jabke hum sab ko khansi, dama aur jild ki beemariyan - la haq hain, unho ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gaisein nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwasten den ke aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- pred:  `band road ke rihaishi habib ullah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalan shuroo ho jata hai jis se saans lena bhi doobhar hota hai jabke hum sab ko khaansi, damma aur jild ki beemariyan la-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badao daar gas nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwastein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- llm:   `ban band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalan shuroo ho jata hai jis se saans lena bhi doobhar hota hai jabke hum sab ko khaansi, damma aur jild ki beemariyan - - la haq hain, unhon ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badao daar gas nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwastein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na ho.`

**dk-000723** char_edits=20 CER=0.1299 WER=0.4074 tags=-
- noisy: `darmiyani tabqe ki badhti huyi taadad ke bais kai nai buland o baala imaraat o rihaishi mansube sheher aur gird o nawah main taamir kiye gaye hen.`
- gold:  `darmiyane tabqe ki badhti hui tadaad ke baais kayi nayi buland wa baala emarat wa rihaishi mansoobe shahar aur gird wa nawaah mein taameer kiye gaye hain.`
- pred:  `darmiyani tabqe ki badhti hui tadaad ke baais kayi nahi buland o balaa amraaat o rihachi mansoob shahar aur gird o nawah mein tamir kiye gaye hain.`
- llm:   `darmiyani tabqe ki badhti hui tadaad ke baais kayi nayi buland wa balaa amraaat wa rihachi mansoob shahar aur gird wa nawah mein tamir kiye gaye hain.`

**dk-000898** char_edits=20 CER=0.1031 WER=0.3514 tags=-
- noisy: `jigar ki is istaqlabi faaliyat ki wajah se is ko bahut se androoni aur bairooni keemiyai marakkabaat se waasta padta hai jo agar aetdaal se hat jayein to imraziyaat-e-jigar ka sabab bante hain.`
- gold:  `jigar ki is istaqlabi faaliyat ki wajah se is ko bohat se andruni aur berooni kimiyayi markabaat se waastah parta hai jo agar aetadaal se hat jayen to imraziyaat - - e jigar ka sabab bante hain.`
- pred:  `jigar ki is istaqlabi faliyat ki wajah se is ko bohat se andruni aur barboni keemiyai marakkabaat se waastah padta hai jo agar aitdaal se haath jayein to imraaziyaat-e-jigar ka sabab bante hain.`
- llm:   `jigar ki is asthlaqeeb faliyat ki wajah se is ko bohat se andruni aur barboni qaimiyaa marakkabaat se waastah padahta hai jo agar aitdaal se haath jayen to imraaziyaat - - e jigar ka sabab bante hain.`

**dk-001125** char_edits=20 CER=0.0707 WER=0.1579 tags=-
- noisy: `jo tarikhi tafsilaat uper darj ki gai hen un ko nigah main rakh kar sure feel par ghor kiya jaye to ye baat achchi tarah samajh main aa jati he ke is surat main is qadr ikhtisar ke saath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun iktifa kiya gaya he.`
- gold:  `jo taareekhi tafsilat oopar darj ki gayi hain un ko nigaah mein rakh kar sure fail par ghor kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is surat mein is qadar akhtasaar ke sath sirf ashaab alfeel par allah taala ke azab ka zikr kar dene par kyun iktefa kiya gaya hai.`
- pred:  `jo tarikhi tafsilat upar darj ki gayi hain un ko nigaah mein rakh kar sure feel par ghora kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is soorat mein is qadar ikhtisar ke sath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun ikhtifa kiya gaya hai.`
- llm:   `jo tarike tafsilat upar darj ki gayi hain un ko nigaah mein rakh kar sure feel par ghora kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is soorat mein is qadar ikhtisar ke sath sirf ashab alifal fee par allah taala ke azab ka zikr kar dene par kyun ikhtifa kiya gaya hai.`

**dk-001314** char_edits=20 CER=0.177 WER=0.2857 tags=-
- noisy: `un ki bivi, parneet kor rukne parliman aur san 2009AD se 2014AD tak wazeere mamlakat baraye umoore kharja raheen.`
- gold:  `un ki biwi, parneet core rukn parliman aur 2009 san ad se 2014 ad tak wazeer mumlikat baraye umoor kharja raheen.`
- pred:  `un ki biwi, parneet kor rukn parliman aur san 2009AD se 2014AD tak wazeer mamilkaat baraye umoor kharja raheen.`
- llm:   `un ki biwi, parneet kor rukn parliman aur san 2009 ad se 2014 ad tak wazeer mamilkaat baraye umoor kharja raheen.`

**dk-002881** char_edits=19 CER=0.1712 WER=0.2222 tags=-
- noisy: `doosri taraf Mahmood Ghaznavi ke do hamlon mein Multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- gold:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sehwan tak phaili khiramathah hukumat khatam ho gayi.`
- pred:  `doosri taraf mahmood ghaznavi ke do hamaalon mein multan se siyon tak phelayi qaraamta hukumat khatam ho gayi.`

**dk-000473** char_edits=18 CER=0.6 WER=0.8333 tags=-
- noisy: `simtiya (tabi'iyyat o hindsa)`
- gold:  `samate (' tabiee at wa hindsa)`
- pred:  `simtiya (tabbi'iyyat o hindsa)`
- llm:   `simtiya (tabbi'iyyat wa hindsa)`

**dk-000801** char_edits=18 CER=0.0525 WER=0.1905 tags=-
- noisy: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ney tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- gold:  `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aitarazat kiye aur is ko badalna chahaa kyunke is mein islami jazbaat numaya thay lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun astaqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- pred:  `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to la-deeni nazaam ke haami anasir ne tarane par sakht aatrazat kiye aur is ko badalnay chahta keunke is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun isteqbal marid aaj bhi turkey ka qaumi tareenah hai.`
- llm:   `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par saakht aatrazat kiye aur is ko badalnay chahta keunke is mein islami jazbaat numaya thay lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun isteqbal marid aaj bhi turkey ka qaumi tareenah hai.`

**dk-000978** char_edits=18 CER=0.1935 WER=0.4444 tags=-
- noisy: `is ka awwalin edition kolkata se 1811AD main aur dusra lucknow se 1868AD main shaaye hua.`
- gold:  `is ka awwaleen edition calcutta se 1811 ad main aur doosra lucknow se 1868 ad main shaya hua.`
- pred:  `is ka awwalin edition kolkata se 1811AD mein aur doosra lucknow se 1868AD mein shaya hua.`
- llm:   `is ka aulaamin edition Kolkata se 1811 ad main aur doosra lucknow se 1868 ad mein shaya hua.`

**dk-001144** char_edits=17 CER=0.0929 WER=0.2286 tags=-
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- pred:  `muraqqid par daarbar 1330 mein tameer kiya gaya jo marabah naama hai aur is ki bulandi 30 fit hai, wast mein aik buland gumbad hai jis par sabz kashi kaar mazayyan kaam kiya gaya hai.`
- llm:   `muraqqid par daarbar 1330 mein taameer kiya gaya jo marabah naama hai aur is ke bulandi 30 footi hai, wast mein aik buland gumbad hai jis par sabz kashi kaar mazayyan kaam kiya gaya hai.`

**dk-002601** char_edits=17 CER=0.0817 WER=0.25 tags=-
- noisy: `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jaame meena, gul o bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jagti, rawan dawan zindagi ki thos haqiqaton se naburad aazma he.`
- gold:  `pakistani ghazal aik taweel irtiqai safar tai karne ke baad aaj jaam meena, gul wa bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jaagte, rawan dawan zindagi ki thos haqeeqaton se nabard aazma hai.`
- pred:  `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jama meena, gul o bulbul aur mahboob ke farzi tasavwrot se nikal kar jeeti jagti, rawan davan zindagi ki those haqeeqaton se naburad azma hai.`
- llm:   `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jama meena, gul wa bulbul aur mahboob ke farzi tasavwrot se nikaal kar jeeti jagti, rawan davan zindagi ki those haqeeqaton se naburad azma hai.`

**dk-003929** char_edits=17 CER=0.1491 WER=0.25 tags=-
- noisy: `main kisi aise shakhs ke saath muzakraat pasand nahi karta ho apne bhadde aur phate purane libas par sharminda ho.`
- gold:  `mein kisi aise shakhs ke sath mazakarat pasand nahi karta ho apne bhadde aur pahtay purane libas par sharminda ho.`
- pred:  `main kisi aise shakhs ke sath mazakraat pasand nahi karta ho apne bhadde aur faate pauran lebas par sharminda ho.`
- llm:   `mein kisi aise shakhs ke sath mazakraat pasand nahi karta ho apne bheed aur faate pauran lebas par sharminda ho.`

**dk-000476** char_edits=16 CER=0.051 WER=0.1765 tags=-
- noisy: `us ko bulandiyon tak pahunchane mein us kee maujoodah body ne bada aham kirdaar ada kiya hai is mein sadar Kaleem Shamim secretary Raja Javed Finance secretary Ishteyaq Ahmad Azad senior naayeb sadar Imran Akbar naayeb sadar Mohammad Imran Mirza naayeb sadar Amir Zamaan Malik naayeb sadar Shakeel Ahmad Shaamil hain.`
- gold:  `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kaleem shamim secretary raja javed finance secretary ishteyaq ahmad azad senior naayeb sadar imran akbar naayeb sadar mohammad imran mirza naayeb sadar amir zaman mulk naayeb sadar shakeel ahmad shaamil hain.`
- pred:  `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kalaam shamim secretary raj javed finance secretary ishteq ahmad azad senior nayebe sadar imran akbar nayebe sadar mohammad imran mirza nayebe sadar ameer zamana mulk nayebe sadar shakeel ahmad shaamil hain.`

**dk-003365** char_edits=16 CER=0.1839 WER=0.375 tags=-
- noisy: `chauthe baab mein aulaad ameerul-momineen Ali bin Abi Talib Alaihis salaam ka zikr hai.`
- gold:  `chothay baab mein aulaad - ameer almomeneen ali bin abi talib alaihi islam ka zikr hai.`
- pred:  `cathey baab mein aulaad ameer al-momineen ali bin abhi talib alaihis sali ka zikr hai.`
- llm:   `cathey baab mein aulaad - ameer - - al momineen ali bin abi talib al sali ka zikr hai.`

**dk-001443** char_edits=15 CER=0.0732 WER=0.2162 tags=-
- noisy: `hukoomati mahakmon mein Publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bada hissa hazam kar jaate hain.`
- gold:  `hukumati mahkamo mein public ke tax ka paisa jo mukhtalif taraqiyati, falahi aur islaahi kamon ke liye mukhtas hota hai is ke zimmedaaraan khirad burd kar ke is fund ka aik bara hissa hazam kar jaate hain.`
- pred:  `hukumati mahakmon mein public ke tax ka paisa jo mukhtalif taraqqiata, falaahi aur islaahi kaamon ke liye makhta hota hai is ke zimmedaaraan khurd bard kar ke is fund ka ek bara hissa hazam kar jaate hain.`
- llm:   `hukumati mahakmon mein public ke tax ka paisa jo mukhtalif taraqqiata, falaahi aur islaahi kaamon ke liye makhta hota hai is ke zimmedaaraan khurd bard kar ke is fund ka aik bara hissa hazam kar jaate hain.`

**dk-000878** char_edits=14 CER=0.0468 WER=0.1176 tags=-
- noisy: `Pakistan ke secular aur liberal khayaalaat ke haamil giroh in tamaam ittehaadiyon aur siyaasi jamaaton kee tashkeel mein pesh pesh rahte hain, is kee ek misaal Muttahida Majlise Amal hai jo Pakistan kee mazhabi siyaasi jamaaton ka ittehaad tha jis kee tashkeel us waqt hukoomat ke karta dharta fauji hukmaraan the.`
- gold:  `pakistan ke secular aur liberal khayalat ke haamil giroh in tamaam athadon aur siyasi jamaaton ki tashkeel mein pesh pesh rahte hain, is ki aik misal muttahida majlis amal hai jo pakistan ki mazhabi siyasi jamaaton ka ittehaad tha jis ki tashkeel us waqt hukumat ke karta dharta fauji hukmaran thay.`
- pred:  `pakistan ke secular aur liberal khayalaat ke haamil giroh in tamaam ittehaadiyoon aur siyasi jamaaton ki tashkeel mein pesh pesh rahte hain, is ki ek misaal muttahida majlis amal hai jo pakistan ki mazhabi siyasi jamaaton ka ittehaad tha jis ki tashkeel us waqt hukumat ke karta dharta fauji hukmaraan the.`
- llm:   `pakistan ke secular aur liberal khayalaat ke haamil giroh in tamaam ittehaadiyoon aur siyasi jamaaton ki tashkeel mein pesh pesh rahte hain, is ki aik misal muttahida majlis amal hai jo pakistan ki mazhabi siyasi jamaaton ka ittehaad tha jis ki tashkeel us waqt hukumat ke karta dharta fauji hukmaraan thay.`

**dk-001005** char_edits=14 CER=0.0619 WER=0.2105 tags=-
- noisy: `baad mein donon Peris mein ek martaba phir ikatthe huye kuchh arsa tak Hemengwe Chicago ke junoob mein raha jahaan wo Toranto Star ke liye reporting ke saath saath maahnaame co operative commonwealth se bataur editor waabista tha.`
- gold:  `baad mein donon paris mein aik martaba phir akhate huye kuch arsa tak hemingway chicago ke junoob mein raha jahan woh toranto stor ke liye reporting ke sath sath mahname co operative commonwealth se bataur editor waabista tha.`
- pred:  `baad mein donon paris mein ek martaba phir ikatthe hue kuch arsa tak hemingway chicago ke junoob mein raha jahan woh toronto star ke liye reporting ke sath sath mahnama ko cooperative commonwealth se bataur editor waabista tha.`
- llm:   `baad mein donon paris mein aik martaba phir akta hai huye kuch arsa tak hemingway chicago ke junoob mein raha jahan woh toronto star ke liye reporting ke sath sath mahnama ko cooperative commonwealth se bataur editor waabista tha.`

## vs rules: 138 rows better, 125 rows worse, 131 equal

### Largest regressions vs rules (top 25)

**dk-000476** +13 char edits
- noisy: `us ko bulandiyon tak pahunchane mein us kee maujoodah body ne bada aham kirdaar ada kiya hai is mein sadar Kaleem Shamim secretary Raja Javed Finance secretary Ishteyaq Ahmad Azad senior naayeb sadar Imran Akbar naayeb sadar Mohammad Imran Mirza naayeb sadar Amir Zamaan Malik naayeb sadar Shakeel Ahmad Shaamil hain.`
- gold:  `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kaleem shamim secretary raja javed finance secretary ishteyaq ahmad azad senior naayeb sadar imran akbar naayeb sadar mohammad imran mirza naayeb sadar amir zaman mulk naayeb sadar shakeel ahmad shaamil hain.`
- rules: `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kaleem shamim secretary raja javed finance secretary ishteyaq ahmad azad senior naayeb sadar imran akbar naayeb sadar mohammad imran mirza naayeb sadar amir zamaan malik naayeb sadar shakeel ahmad shaamil hain.`
- hybrid: `us ko bulandiyon tak pahunchane mein us ki maujoodah body ne bara aham kirdaar ada kiya hai is mein sadar kalaam shamim secretary raj javed finance secretary ishteq ahmad azad senior nayebe sadar imran akbar nayebe sadar mohammad imran mirza nayebe sadar ameer zamana mulk nayebe sadar shakeel ahmad shaamil hain.`

**dk-002510** +12 char edits
- noisy: `inqalabaat tabiyaa ke munazir jameela hain.`
- gold:  `inqalabat tabiyaa ke manazir jameela hain.`
- rules: `inqalabaat tabiyaa ke munazir jameela hain.`
- hybrid: `inqilbaat tabeeyaat ke munaqar jamaila hain.`

**dk-002305** +9 char edits
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- rules: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un ki bohat se ibaadat gaahon par hamle bhi kiye gaye.`
- hybrid: `65 is dauraan mein sikhon ko kadhi azmaaishon se guzarana pada, un ke pur-ameen mazaaheron aur be gunaah zayedarin par laythiyaan barsey gayin, hawala zindan kiya gaya aur un ki bohat se ibadat gaahon par hamle bhi kiye gaye.`

**dk-003929** +9 char edits
- noisy: `main kisi aise shakhs ke saath muzakraat pasand nahi karta ho apne bhadde aur phate purane libas par sharminda ho.`
- gold:  `mein kisi aise shakhs ke sath mazakarat pasand nahi karta ho apne bhadde aur pahtay purane libas par sharminda ho.`
- rules: `main kisi aise shakhs ke sath muzakraat pasand nahi karta ho apne bhadde aur phate purane libas par sharminda ho.`
- hybrid: `main kisi aise shakhs ke sath mazakraat pasand nahi karta ho apne bhadde aur faate pauran lebas par sharminda ho.`

**dk-003688** +8 char edits
- noisy: `aakhri mardum shumaari 2011 mein hui thi aur agli mardun shumaari 2021 mein hogi.`
- gold:  `aakhri mardum shumaari 2011 mein hui thi aur agli mardum shumaari 2021 mein hogi.`
- rules: `aakhri mardum shumaari 2011 mein hui thi aur agli mardun shumaari 2021 mein hogi.`
- hybrid: `aakhri mardoom shumali 2011 mein hui thi aur agle mardoom shumali 2021 mein hogi.`

**dk-001144** +7 char edits
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- rules: `muraqqid par darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- hybrid: `muraqqid par daarbar 1330 mein tameer kiya gaya jo marabah naama hai aur is ki bulandi 30 fit hai, wast mein aik buland gumbad hai jis par sabz kashi kaar mazayyan kaam kiya gaya hai.`

**dk-001589** +7 char edits
- noisy: `ginti mein ise aik hazaar saat sau chauhattar ya satrah sau chauhattar bola jaata hai.`
- gold:  `ginti mein ise aik hazaar saat sau chauhattar ya satrah sau chauhattar bola jata hai.`
- rules: `ginti mein ise aik hazaar saat sau chauhattar ya satrah sau chauhattar bola jaata hai.`
- hybrid: `ginti mein ise aik hazaar saat sau chahutar ya satrah sau chahutar bola jata hai.`

**dk-002120** +7 char edits
- noisy: `jarwislew heroski aik check kemiadan aur mujid the un ka shoba peelurelugraphi tha.`
- gold:  `jarwislew heroski aik check kemiadan aur mujid thay un ka shoba peelurelugraphi tha.`
- rules: `jarwislew heroski aik check kemiadan aur mujid the un ka shoba peelurelugraphi tha.`
- hybrid: `jarwislew heroski aik check khamidan aur mujid the un ka shoba peelerugraphe tha.`

**dk-001833** +6 char edits
- noisy: `teesri aur aakhri qism qazaaye muallaq kee hai, jis tak Allah Taala ke aksar saaleh aur nek bandon kee rasaayi ho sakti hai khwaah wo Allah Taala kee ata se ho ya Nabi Akram sallallahu alaihi wa aalihi wasallam kee shafaat se ho ya aulia karaam kee duaon se, waalidain kee khidmat se ya sadqa wa khairaat se ho.`
- gold:  `teesri aur aakhri qism qazaaye malaq ki hai, jis tak allah taala ke aksar saleh aur nek bandon ki rasaayi ho sakti hai khwah woh allah taala ki ata se ho ya nabi akram sallallahu alaihi wa aalihi wasallam ki shafaat se ho ya aulya karaam ki duaon se, waaldain ki khidmat se ya sadqa wa khairaat se ho.`
- rules: `teesri aur aakhri qism qazaaye muallaq ki hai, jis tak allah taala ke aksar saaleh aur nek bandon ki rasaayi ho sakti hai khwaah woh allah taala ki aata se ho ya nabi akram sallallahu alaihi wa aalihi wasallam ki shafaat se ho ya aulia karaam ki duaon se, waalidain ki khidmat se ya sadqa wa khairaat se ho.`
- hybrid: `teesri aur aakhri qism qazeey muallaq ki hai, jis tak allah taala ke aksar saaleh aur neek bandon ki rasaayi ho sakti hai khwah woh allah taala ki aata se ho ya nabi akram sallallahu alaihi wa aalihi wasallam ki shafat se ho ya aula karaam ki duaon se, walidain ki khidmat se ya sadqa wa khairat se ho.`

**dk-002532** +6 char edits
- noisy: `krownensha (tehran)`
- gold:  `krownensha (tehran)`
- rules: `krownensha (tehran)`
- hybrid: `corinnshah (tehran)`

**dk-002533** +6 char edits
- noisy: `Hamid Raza ko is waqt unhein zulfaqar Ali bhutoo ke qareebi doston mein samjha jata tha.`
- gold:  `hamid raza ko is waqt unhain zulfiqar ali bhutto ke qareebi doston mein samjha jata tha.`
- rules: `hamid raza ko is waqt unhein zulfaqar ali bhutoo ke qareebi doston mein samjha jata tha.`
- hybrid: `hamid raza ko is waqt unhein zulqafar ali bhooton ke qareebi daston mein samjha jata tha.`

**dk-002601** +6 char edits
- noisy: `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jaame meena, gul o bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jagti, rawan dawan zindagi ki thos haqiqaton se naburad aazma he.`
- gold:  `pakistani ghazal aik taweel irtiqai safar tai karne ke baad aaj jaam meena, gul wa bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jaagte, rawan dawan zindagi ki thos haqeeqaton se nabard aazma hai.`
- rules: `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jaame meena, gul o bulbul aur mahboob ke farzi tasawwurat se nikal kar jeeti jagti, rawan dawan zindagi ki thos haqiqaton se naburad aazma hai.`
- hybrid: `pakistani ghazal aik taweel irtiqai safar tay karne ke baad aaj jama meena, gul o bulbul aur mahboob ke farzi tasavwrot se nikal kar jeeti jagti, rawan davan zindagi ki those haqeeqaton se naburad azma hai.`

**dk-003586** +6 char edits
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- rules: `aur afaale hasana mein log us ke naqshe qadam par chalte hain isi maana ki taraf ishara karte hue ali ibne abhi talib ne farmaya ke ulama tha qayamat baaqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baaqi rehte hain hibr ki jama ahbar aati hai.`
- hybrid: `aur afal hasna mein log us ke naqshe qadam par chalte hain isi maana ki taraf ashrah karte hue ali ibne abhi talib ne farmaya ke ulama tha qayamat baaqi rahen ge agarche un ki shakhsiyat is duniya se fana ho jati hain lekin un ke asar logon ke dilon par baaqi rahte hain hibr ki jama ahbaar aati hai.`

**dk-001105** +5 char edits
- noisy: `woh government college university lahore "philosophy and under disciplinary sidees department" mein falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- gold:  `woh government college university lahore " philosophy and inter disciplinary sidees department " mein falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- rules: `woh government college university lahore "philosophy and under disciplinary sidees department" main falsafa e mazhab, classical aur modern muslim philosophy ki professor hain.`
- hybrid: `woh government college university lahore "philosophy and under disciplinary sidesh department" main falsafa e mazhab, classik aur modern muslim philosophy ki professor hain.`

**dk-001763** +5 char edits
- noisy: `agar zameen nahri hai ya ise khud tube well se seeraab kiya ja sakta hai aur is ka nasaab paidawar ke uthte waqt beeswan hissa allah ki raah mein dena wajib hai.`
- gold:  `agar zameen nahri hai ya ise khud tube well se seraab kiya ja sakta hai aur is ka nisab paidawar ke uthte waqt beeswan hissa allah ki raah mein dena wajib hai.`
- rules: `agar zameen nahri hai ya ise khud tube well se seeraab kiya ja sakta hai aur is ka nasaab paidawar ke uthte waqt beeswan hissa allah ki raah mein dena wajib hai.`
- hybrid: `agar zameen nahari hai ya ise khud tube well se serabit kiya ja sakta hai aur is ka nasaab paidawar ke uthte waqt biswan hissa allah ki raah mein dena wajib hai.`

**dk-002088** +5 char edits
- noisy: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jany laga jo 25 November 1845 se 31 May 1930 tak baqaidagi se wusool kiya gaya.`
- gold:  `pul ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baaqaidgy se wasool kiya gaya.`
- rules: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jane laga jo 25 november 1845 se 31 may 1930 tak baqaidagi se wusool kiya gaya.`
- hybrid: `peelay ke iftitah ke baad teen roz tak is par se guzaar muft tha lekin is ke baad mahsol wasool kiya jane laga jo 25 november 1845 se 31 may 1930 tak baqaidaagi se wasool kiya gaya.`

**dk-002313** +5 char edits
- noisy: `ek milti julti istelaah, Keete, Modern Solovak zabanon ne bahut zyada kasrat se China ke liye istemaal kee hai.`
- gold:  `aik milti jalti istelaah, keete, modern solovak zabanon ne bohat zyada kasrat se china ke liye istemaal ki hai.`
- rules: `ek milti julti istelaah, keete, modern solovak zabanon ne bohat zyada kasrat se china ke liye istemaal ki hai.`
- hybrid: `ek milti jalti asthlahath, keete, modern solowak zabanon ne bohat zyada kasaat se china ke liye istemaal ki hai.`

**dk-002885** +5 char edits
- noisy: `Keni Sogimori kee taraf se tashkeel diya gaya, ye sab se pahle video games pokemon red aur blue aur in kee tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, Spenof unwaanaat aur saath saath harkat pazeeree ke muwaafiqat mein shaya hua.`
- gold:  `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein franchise ke mukhtalif saman, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- rules: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- hybrid: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tartebon mein shaya hua aur baad mein frenchise ke mukhtalif saman, spenof anwaaataat aur sath sath harkat pazeeree ke maafqat mein shaya hua.`

**dk-003070** +5 char edits
- noisy: `bacha ginnay ko jo baithy to boorha ho jaye`
- gold:  `bacha ginnay ko jo baithe to boodha ho jaye`
- rules: `bacha ginnay ko jo baithe to boorha ho jaye`
- hybrid: `bacha gayin ko jo baithe to boorha ho jaye`

**dk-003177** +5 char edits
- noisy: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata he jabke satah par darjae hararat andazan 5000 degree centi grade rehta he.`
- gold:  `badalon ke balayi sire par darja hararat manfi 218 degree tak pahunch jata hai jabke satah par darja hararat andaza 5000 degree centi grade rahta hai.`
- rules: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata hai jabke satah par darjae hararat andazan 5000 degree centi grade rehta hai.`
- hybrid: `badalon ke balai sir par darjae harrati manfi 218 degree tak pahunch jata hai jabke satah par darjae harrati andazan 5000 degree centi grade rehta hai.`

**dk-000581** +4 char edits
- noisy: `nazm Amrita Pritam ne hijrat ke waqt Rail gaadi mein likhi thi is ka zikr unhon ne apni aap beeti Raseedi Ticket mein kiya hai.`
- gold:  `nazam amrita pritam ne hijrat ke waqt rail gaadi mein likhi thi is ka zikr unhon ne apni aap beeti raseedi ticket mein kiya hai.`
- rules: `nazm amrita pritam ne hijrat ke waqt rail gaadi mein likhi thi is ka zikr unhon ne apni aap beeti raseedi ticket mein kiya hai.`
- hybrid: `nazeem amritaa pritam ne hijrat ke waqt rail gaddi mein likhi thi is ka zikr unhon ne apni aap beati raseedi ticket mein kiya hai.`

**dk-001814** +4 char edits
- noisy: `jo bahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- gold:  `jo baahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- rules: `jo bahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- hybrid: `jo bahar waadi mein muyassar hai aur galiban yahan se mitti ki yeh teh jamaayi gayi hogi.`

**dk-002881** +4 char edits
- noisy: `doosri taraf Mahmood Ghaznavi ke do hamlon mein Multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- gold:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sehwan tak phaili khiramathah hukumat khatam ho gayi.`
- rules: `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- hybrid: `doosri taraf mahmood ghaznavi ke do hamaalon mein multan se siyon tak phelayi qaraamta hukumat khatam ho gayi.`

**dk-003112** +4 char edits
- noisy: `ghair rasmi rehnuma ubhartay hain lekin fori taur par peelay rang jackets ki taraf se tashadud ke sath mustarad kar dyajata hai.`
- gold:  `ghair rasmi rahnuma ubhartay hain lekin fori taur par peelay rang jackets ki taraf se tashaddud ke sath mustarad kar dyajata hai.`
- rules: `ghair rasmi rehnuma ubhartay hain lekin fori taur par peelay rang jackets ki taraf se tashaddud ke sath mustarad kar dyajata hai.`
- hybrid: `ghair rasmee rahnuma abhatay hain lekin fori taur par peelay rang jackets ki taraf se tashaddud ke sath mustarad kar dyaata hai.`

**dk-003119** +4 char edits
- noisy: `arazi raqba ki eikayian (pakistan)`
- gold:  `araazi raqba ki ekaeeyan (pakistan)`
- rules: `arazi raqba ki eikayian (pakistan)`
- hybrid: `ariji rukabah ki ekaiyan (pakistan)`
