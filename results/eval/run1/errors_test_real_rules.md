# Errors: test_real / rules

- rows: 394 · CER 0.0546 · WER 0.1872
- rows with any word error: 327
- share of all char edits from the worst 10 rows: **13.5%**; from the worst 10% (39 rows): **36.5%**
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
| missed | 957 | 956 | 0 | 0 | 1 |
| over_corrected | 36 | 36 | 0 | 0 | 0 |
| wrong_fix | 46 | 46 | 0 | 0 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 24× `ek` → gold `aik` / pred `ek`
- 20× `ki` → gold `ke` / pred `ki`
- 11× `jaata` → gold `jata` / pred `jaata`
- 8× `the` → gold `thay` / pred `the`
- 5× `they` → gold `thay` / pred `they`
- 4× `kai` → gold `kayi` / pred `kai`
- 4× `ban` → gold `bin` / pred `ban`
- 4× `aaghaz` → gold `aaghaaz` / pred `aaghaz`
- 4× `daur` → gold `dur` / pred `daur`
- 4× `jaa` → gold `ja` / pred `jaa`
- 4× `dono` → gold `donon` / pred `dono`
- 4× `ziyada` → gold `zyada` / pred `ziyada`
- 4× `falaahi` → gold `falahi` / pred `falaahi`
- 3× `jang` → gold `jung` / pred `jang`
- 3× `darya` → gold `dariya` / pred `darya`
- 3× `jaati` → gold `jati` / pred `jaati`
- 3× `tahwaar` → gold `tehwar` / pred `tahwaar`
- 3× `chhota` → gold `chota` / pred `chhota`
- 3× `laa` → gold `la` / pred `laa`
- 3× `aeye` → gold `aaye` / pred `aeye`
- 3× `main` → gold `mein` / pred `main`
- 3× `nah` → gold `na` / pred `nah`
- 3× `siyaasi` → gold `siyasi` / pred `siyaasi`
- 3× `jahaan` → gold `jahan` / pred `jahaan`
- 3× `star` → gold `stor` / pred `star`

### Top over_corrected (noisy → gold / pred)

- 6× `huye` → gold `huye` / pred `hue`
- 4× `bi` → gold `bi` / pred `bhi`
- 3× `main` → gold `main` / pred `mein`
- 3× `kiya` → gold `kiya` / pred `kya`
- 3× `abi` → gold `abi` / pred `abhi`
- 2× `raah` → gold `raah` / pred `raha`
- 2× `mein` → gold `mein` / pred `main`
- 2× `baqi` → gold `baqi` / pred `baaqi`
- 1× `aye` → gold `aye` / pred `aaye`
- 1× `hindsa` → gold `hindsa` / pred `o hindsa`
- 1× `karen` → gold `karen` / pred `karein`
- 1× `den` → gold `den` / pred `dein`
- 1× `awwal` → gold `awwal` / pred `awal`
- 1× `ata` → gold `ata` / pred `aata`
- 1× `aslam` → gold `aslam` / pred `assalam`
- 1× `taalluq` → gold `taalluq` / pred `taaluq`
- 1× `taraqqi` → gold `taraqqi` / pred `taraqi`
- 1× `ta` → gold `ta` / pred `tha`
- 1× `maroof` → gold `maroof` / pred `ne maroof`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 2× `nai` → gold `nayi` / pred `nahi`
- 2× `he` → gold `hai` / pred `hi`
- 2× `karkay` → gold `karke` / pred `kar ke`
- 1× `han` → gold `hin` / pred `haan`
- 1× `kee taiyaari` → gold `tayari` / pred `taiyaari`
- 1× `kee farahmi` → gold `faraahmi` / pred `farahmi`
- 1× `saqaafat kee` → gold `saqafat` / pred `saqaafat`
- 1× `kee khushbu` → gold `khushboo` / pred `khushbu`
- 1× `yahodi` → gold `yahudi` / pred `yahoodi`
- 1× `simtiya tabi'iyyat` → gold `samate tabiee` / pred `simtiya`
- 1× `tabi'iyyat o` → gold `at wa` / pred `tabi'iyyat`
- 1× `the ki ek` → gold `thay ke` / pred `the`
- 1× `ek` → gold `aik` / pred `ki ek`
- 1× `idara he` → gold `idaarah` / pred `idara`
- 1× `jahan` → gold `hai` / pred `hi`
- 1× `kee` → gold `ke` / pred `ki`
- 1× `misaal` → gold `aik` / pred `ek`
- 1× `kahkashaon kee` → gold `kahkashaaon` / pred `kahkashaon`
- 1× `raushni kee` → gold `roshni` / pred `raushni`
- 1× `see` → gold `si` / pred `se`
- 1× `kee darkhwaast` → gold `darkhwast` / pred `darkhwaast`
- 1× `pheli` → gold `phaili` / pred `pehli`
- 1× `kee chauthi` → gold `chothi` / pred `chauthi`
- 1× `lee` → gold `li` / pred `lee ki`

## Worst 25 rows (by char edits)

**dk-002712** char_edits=35 CER=0.0837 WER=0.2778 tags=-
- noisy: `inhen do hazaar teen mein Balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talluq kakur qabeeley se hai aur un ke abao ajdaad Balochistan ke zila sob se hijrat karkay Peshawar aeye they lehaza taenati ke waqt balouch aur pshtonon ke mumkina aitraaz ko rafa karne ke liye sarkari taur par inhen Balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- gold:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur choonki un ka taalluq kakar qabile se hai aur un ke aabao ajdaad balochistan ke zila zob se hijrat karke peshawar aaye thay lihaaza tahaiynatee ke waqt baloch aur pashtunon ke mumkina aetaras ko rafaa karne ke liye sarkari taur par inhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaai gayi.`
- pred:  `inhen do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talluq kakur qabeeley se hai aur un ke abao ajdaad balochistan ke zila sob se hijrat kar ke peshawar aeye they lehaza taenati ke waqt balouch aur pshtonon ke mumkina aitraaz ko rafa karne ke liye sarkari taur par inhen balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`

**dk-002918** char_edits=32 CER=0.0994 WER=0.2459 tags=-
- noisy: `jab khitti simt dugni ho jati hai, to tawanai ki kasafat aath gina se kam hoti hai; asheaie tawanai ki kasafat is se bhi ziyada is waqt kam hoti hai jab kaayenaat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateejay mein foton ke muntashir honay ke ilawa hota hai.`
- gold:  `jab khatee simt dugni ho jati hai, to tawanai ki kasafat aath guna se kam hoti hai; ahsayayi tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phailti hai kyunke har photon ka tole mauj khainchta (surkh mantaqli ki taraf ho jata) hai, yeh phelao ke nateeje mein photon ke muntashar hone ke alawa hota hai.`
- pred:  `jab khitti simt dugni ho jati hai, to tawanai ki kasafat aath gina se kam hoti hai; asheaie tawanai ki kasafat is se bhi ziyada is waqt kam hoti hai jab kaayenaat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateejay mein foton ke muntashir hone ke ilawa hota hai.`

**dk-001975** char_edits=27 CER=0.0626 WER=0.2464 tags=-
- noisy: `Minhaj Welfare Foundation, tahreek Minhajul Quran ka falaahi idaarah hai, jis kee buniyaad 17 October 1989 mein rakhi gayi. Ye falaahi idaarah qudrati aafaat mein hangaami imdaadi sargarmiyon mein hissa lene ke alaawah mustaqil naueeyat ke falaahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon kee taaleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahaara jodon kee ijtemayi shadiyaan waghairah shaamil hain.`
- gold:  `minhaaj welfare foundation, tehreek minhaaj alquran ka falahi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falahi idaarah qudrati aafaat mein hungami imdaadi sargarmiyon mein hissa lene ke alawa mustaqil nauyiat ke falahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahara bachchon ki taleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahara jodon ki ijtemayee shadian waghaira shaamil hain.`
- pred:  `minhaj welfare foundation, tahreek minhajul quran ka falaahi idaarah hai, jis ki buniyaad 17 october 1989 mein rakhi gayi. yeh falaahi idaarah qudrati aafaat mein hangaami imdaadi sargarmiyon mein hissa lene ke alaawah mustaqil naueeyat ke falaahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon ki taaleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahaara jodon ki ijtemayi shadiyaan waghairah shaamil hain.`

**dk-001325** char_edits=26 CER=0.082 WER=0.2167 tags=-
- noisy: `web safhaat per talaash wale box aam taur per saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawaal mein dakhil karne ki ijazat di jaati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya ziyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- gold:  `web safhaat par talaash waale books aam taur par saarfeen ko web talaash ke engine server side screept mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka ddaita bees in andrajat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- pred:  `web safhaat par talaash wale box aam taur par saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawaal mein dakhil karne ki ijazat di jaati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya ziyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`

**dk-000658** char_edits=22 CER=0.0439 WER=0.1935 tags=-
- noisy: `band road ke rihaishi Habib Ullah aur Mohammad Akram ne bataya ke hamare ghar ke qareeb raat hote hi Plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki ham sab ko khaansi, damma aur jild kee beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain ham ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- gold:  `band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalna shuroo ho jata hai jis se saans lena bhi dobhar hota hai jabke hum sab ko khansi, dama aur jild ki beemariyan - la haq hain, unho ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gaisein nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwasten den ke aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- pred:  `band road ke rihaishi habib ullah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki hum sab ko khaansi, damma aur jild ki beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain hum ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`

**dk-000723** char_edits=22 CER=0.1429 WER=0.5185 tags=-
- noisy: `darmiyani tabqe ki badhti huyi taadad ke bais kai nai buland o baala imaraat o rihaishi mansube sheher aur gird o nawah main taamir kiye gaye hen.`
- gold:  `darmiyane tabqe ki badhti hui tadaad ke baais kayi nayi buland wa baala emarat wa rihaishi mansoobe shahar aur gird wa nawaah mein taameer kiye gaye hain.`
- pred:  `darmiyani tabqe ki badhti huyi taadad ke bais kai nahi buland o baala imaraat o rihaishi mansube sheher aur gird o nawah mein taamir kiye gaye hain.`

**dk-001125** char_edits=22 CER=0.0777 WER=0.193 tags=-
- noisy: `jo tarikhi tafsilaat uper darj ki gai hen un ko nigah main rakh kar sure feel par ghor kiya jaye to ye baat achchi tarah samajh main aa jati he ke is surat main is qadr ikhtisar ke saath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun iktifa kiya gaya he.`
- gold:  `jo taareekhi tafsilat oopar darj ki gayi hain un ko nigaah mein rakh kar sure fail par ghor kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is surat mein is qadar akhtasaar ke sath sirf ashaab alfeel par allah taala ke azab ka zikr kar dene par kyun iktefa kiya gaya hai.`
- pred:  `jo tarikhi tafsilaat uper darj ki gayi hain un ko nigah mein rakh kar sure feel par ghor kiya jaye to yeh baat achchi tarah samajh mein aa jati hai ke is surat mein is qadr ikhtisar ke sath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun iktifa kiya gaya hai.`

**dk-001314** char_edits=21 CER=0.1858 WER=0.4286 tags=-
- noisy: `un ki bivi, parneet kor rukne parliman aur san 2009AD se 2014AD tak wazeere mamlakat baraye umoore kharja raheen.`
- gold:  `un ki biwi, parneet core rukn parliman aur 2009 san ad se 2014 ad tak wazeer mumlikat baraye umoor kharja raheen.`
- pred:  `un ki biwi, parneet kor rukne parliman aur san 2009AD se 2014AD tak wazeere mamlakat baraye umoore kharja raheen.`

**dk-000282** char_edits=20 CER=0.0623 WER=0.1884 tags=-
- noisy: `jis ke ba-as insaan apne nafs par qabu paa leta hai aur Khuda ke hukum kee izzat aur azmat us ke dil mein aisi jaaguzeen ho jaati hai ki koi jazba is par ghalib nahin aata aur ye zaahir hai ki ek Musalman Kuda ke hukum kee wajah se haraam naajaayez aur gandi aadatein chhod de ga aur un ke irtekaab kee kabhi jurrat na kare ga.`
- gold:  `jis ke - ba as insaan apne nafs par qabu paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaagazen ho jati hai ke koi jazba is par ghalib nahi aata aur yeh zaahir hai ke aik musalman khuda ke hukum ki wajah se haram najaiz aur gandi aadatein chhod de ga aur un ke irtakaab ki kabhi jurat na kare ga.`
- pred:  `jis ke ba-as insaan apne nafs par qabu paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaaguzeen ho jaati hai ki koi jazba is par ghalib nahi aata aur yeh zaahir hai ki ek musalman kuda ke hukum ki wajah se haraam naajaayez aur gandi aadatein chhod de ga aur un ke irtekaab ki kabhi jurrat na kare ga.`

**dk-000930** char_edits=20 CER=0.0599 WER=0.2419 tags=-
- noisy: `kahkashaon kee jasaamat ka andaaza mahaz is baat se lagaaya jaa sakta hai ki wo kahkashaan jis mein hamaara nizaame shamsi maujood hai (jaadah sher) wo is qadar badi hai ki us ke ek sire se doosre sire tak pahunchne ke liye (agar raushni kee raftaar se safar kiya jaaye) to qareeban 100000 saal ka arsa darkaar hoga yaani 100000 noori saal.`
- gold:  `kahkashaaon ki jasamat ka andaza mehaz is baat se lagaya ja sakta hai ke woh kahkashaan jis mein humara nazaam shamsi maujood hai (jaadu sheri) woh is qadar badi hai ke us ke aik sire se doosre sire tak pahunchne ke liye (agar roshni ki raftaar se safar kiya jaye) to qareeban 100000 saal ka arsa darkaar hoga yaani 100000 noori saal.`
- pred:  `kahkashaon ki jasaamat ka andaaza mahaz is baat se lagaaya jaa sakta hai ki woh kahkashaan jis mein hamaara nizaame shamsi maujood hai (jaadah sher) woh is qadar badi hai ki us ke ek sire se doosre sire tak pahunchne ke liye (agar raushni ki raftaar se safar kiya jaaye) to qareeban 100000 saal ka arsa darkaar hoga yaani 100000 noori saal.`

**dk-000978** char_edits=20 CER=0.2151 WER=0.5 tags=-
- noisy: `is ka awwalin edition kolkata se 1811AD main aur dusra lucknow se 1868AD main shaaye hua.`
- gold:  `is ka awwaleen edition calcutta se 1811 ad main aur doosra lucknow se 1868 ad main shaya hua.`
- pred:  `is ka awwalin edition kolkata se 1811AD mein aur doosra lucknow se 1868AD mein shaaye hua.`

**dk-002425** char_edits=20 CER=0.102 WER=0.2424 tags=-
- noisy: `sunn 2007 mein unhon ne Ladli luxmi Yujana, kannyadaan Yujana aur bachhiyon ko paida hotay hi qatal kardainay se bachao ke liye zanani suraksha Yujana jaisay mansoobay riyasat mein muta-arif kiye.`
- gold:  `san 2007 mein unhon ne ladli lakshmi yujana, kannyadaan yujana aur bachchiyon ko paida hote hi qatl kardainay se bachao ke liye zanani suraksha yujana jaise mansoobe riyasat mein - mat aarif kiye.`
- pred:  `sun 2007 mein unhon ne ladli luxmi yujana, kannyadaan yujana aur bachiyon ko paida hote hi qatal kardainay se bachao ke liye zanani suraksha yujana jaise mansoobay riyasat mein muta-arif kiye.`

**dk-000878** char_edits=19 CER=0.0635 WER=0.1961 tags=-
- noisy: `Pakistan ke secular aur liberal khayaalaat ke haamil giroh in tamaam ittehaadiyon aur siyaasi jamaaton kee tashkeel mein pesh pesh rahte hain, is kee ek misaal Muttahida Majlise Amal hai jo Pakistan kee mazhabi siyaasi jamaaton ka ittehaad tha jis kee tashkeel us waqt hukoomat ke karta dharta fauji hukmaraan the.`
- gold:  `pakistan ke secular aur liberal khayalat ke haamil giroh in tamaam athadon aur siyasi jamaaton ki tashkeel mein pesh pesh rahte hain, is ki aik misal muttahida majlis amal hai jo pakistan ki mazhabi siyasi jamaaton ka ittehaad tha jis ki tashkeel us waqt hukumat ke karta dharta fauji hukmaran thay.`
- pred:  `pakistan ke secular aur liberal khayaalaat ke haamil giroh in tamaam ittehaadiyon aur siyaasi jamaaton ki tashkeel mein pesh pesh rahte hain, is ki ek misaal muttahida majlise amal hai jo pakistan ki mazhabi siyaasi jamaaton ka ittehaad tha jis ki tashkeel us waqt hukoomat ke karta dharta fauji hukmaraan the.`

**dk-000898** char_edits=18 CER=0.0928 WER=0.3514 tags=-
- noisy: `jigar ki is istaqlabi faaliyat ki wajah se is ko bahut se androoni aur bairooni keemiyai marakkabaat se waasta padta hai jo agar aetdaal se hat jayein to imraziyaat-e-jigar ka sabab bante hain.`
- gold:  `jigar ki is istaqlabi faaliyat ki wajah se is ko bohat se andruni aur berooni kimiyayi markabaat se waastah parta hai jo agar aetadaal se hat jayen to imraziyaat - - e jigar ka sabab bante hain.`
- pred:  `jigar ki is istaqlabi faaliyat ki wajah se is ko bohat se androoni aur bairooni keemiyai marakkabaat se waasta padta hai jo agar aetdaal se hat jayein to imraziyaat-e-jigar ka sabab bante hain.`

**dk-000473** char_edits=17 CER=0.5667 WER=0.8333 tags=-
- noisy: `simtiya (tabi'iyyat o hindsa)`
- gold:  `samate (' tabiee at wa hindsa)`
- pred:  `simtiya (tabi'iyyat o hindsa)`

**dk-002305** char_edits=17 CER=0.0762 WER=0.2195 tags=-
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- pred:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un ki bohat se ibaadat gaahon par hamle bhi kiye gaye.`

**dk-002060** char_edits=16 CER=0.0816 WER=0.1818 tags=-
- noisy: `Jauhri tajurbaat se jauhri hathiyaron ke kaam karne ke tareeqae kaar, mukhtalif haalaat mein un kee kaarkardagi aur mukhtalif saakhton par in ke asraat ke baare mein maaloomaat haasil kee ja sakti hain.`
- gold:  `johari tajrubat se johari hathiyaron ke kaam karne ke tariqa kaar, mukhtalif halaat mein un ki kaarkardagi aur mukhtalif saakhton par in ke asraat ke baray mein maaloomaat haasil ki ja sakti hain.`
- pred:  `jauhri tajurbaat se jauhri hathiyaron ke kaam karne ke tareeqae kaar, mukhtalif haalaat mein un ki kaarkardagi aur mukhtalif saakhton par in ke asraat ke baare mein maaloomaat haasil ki ja sakti hain.`

**dk-003586** char_edits=16 CER=0.0533 WER=0.25 tags=-
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- pred:  `aur afaale hasana mein log us ke naqshe qadam par chalte hain isi maana ki taraf ishara karte hue ali ibne abhi talib ne farmaya ke ulama tha qayamat baaqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baaqi rehte hain hibr ki jama ahbar aati hai.`

**dk-000801** char_edits=15 CER=0.0437 WER=0.1746 tags=-
- noisy: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ney tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- gold:  `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aitarazat kiye aur is ko badalna chahaa kyunke is mein islami jazbaat numaya thay lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun astaqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- pred:  `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ne tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`

**dk-001005** char_edits=15 CER=0.0664 WER=0.2105 tags=-
- noisy: `baad mein donon Peris mein ek martaba phir ikatthe huye kuchh arsa tak Hemengwe Chicago ke junoob mein raha jahaan wo Toranto Star ke liye reporting ke saath saath maahnaame co operative commonwealth se bataur editor waabista tha.`
- gold:  `baad mein donon paris mein aik martaba phir akhate huye kuch arsa tak hemingway chicago ke junoob mein raha jahan woh toranto stor ke liye reporting ke sath sath mahname co operative commonwealth se bataur editor waabista tha.`
- pred:  `baad mein donon peris mein ek martaba phir ikatthe hue kuch arsa tak hemengwe chicago ke junoob mein raha jahaan woh toranto star ke liye reporting ke sath sath maahnaame co operative commonwealth se bataur editor waabista tha.`

**dk-001443** char_edits=15 CER=0.0732 WER=0.2432 tags=-
- noisy: `hukoomati mahakmon mein Publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bada hissa hazam kar jaate hain.`
- gold:  `hukumati mahkamo mein public ke tax ka paisa jo mukhtalif taraqiyati, falahi aur islaahi kamon ke liye mukhtas hota hai is ke zimmedaaraan khirad burd kar ke is fund ka aik bara hissa hazam kar jaate hain.`
- pred:  `hukoomati mahakmon mein publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bara hissa hazam kar jaate hain.`

**dk-002881** char_edits=15 CER=0.1351 WER=0.2222 tags=-
- noisy: `doosri taraf Mahmood Ghaznavi ke do hamlon mein Multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- gold:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sehwan tak phaili khiramathah hukumat khatam ho gayi.`
- pred:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`

**dk-003365** char_edits=15 CER=0.1724 WER=0.4375 tags=-
- noisy: `chauthe baab mein aulaad ameerul-momineen Ali bin Abi Talib Alaihis salaam ka zikr hai.`
- gold:  `chothay baab mein aulaad - ameer almomeneen ali bin abi talib alaihi islam ka zikr hai.`
- pred:  `chauthe baab mein aulaad ameerul-momineen ali bin abhi talib alaihis salaam ka zikr hai.`

**dk-001204** char_edits=14 CER=0.1261 WER=0.2857 tags=-
- noisy: `rally ne pur-tashaddud rukh ikhteyaar kar liya aur hifaazati hisaar ko tod kar masjid ko munhadim kar diya gaya.`
- gold:  `rally ne - par tashaddud rukh ikhtiyar kar liya aur hifazati hasar ko tod kar masjid ko munhadim kar diya gaya.`
- pred:  `rally ne pur-tashaddud rukh ikhteyaar kar liya aur hifaazati hisaar ko tod kar masjid ko munhadim kar diya gaya.`

**dk-001352** char_edits=14 CER=0.0515 WER=0.1818 tags=-
- noisy: `is soorat ka mauzoo insaan ko duniya mein us kee haqeeqee haisiyat se aagaah karna aur ye batana hai ki agar wo apni is haisiyat ko theek theek samajh kar shukr ka rawaiya ikhteyaar kare to is ka anjaam kya hoga aur kufr kee raah chale to kis anjaam se wo do-chaar hoga.`
- gold:  `is surat ka mauzoo insaan ko duniya mein us ki haqeeqi haisiyat se aagaah karna aur yeh batana hai ke agar woh apni is haisiyat ko theek theek samajh kar shukar ka rawaiya ikhtiyar kare to is ka anjaam kiya hoga aur kufr ki raah chale to kis anjaam se woh - do chaar hoga.`
- pred:  `is soorat ka mauzoo insaan ko duniya mein us ki haqeeqee haisiyat se aagaah karna aur yeh batana hai ki agar woh apni is haisiyat ko theek theek samajh kar shukr ka rawaiya ikhteyaar kare to is ka anjaam kya hoga aur kufr ki raha chale to kis anjaam se woh do-chaar hoga.`
