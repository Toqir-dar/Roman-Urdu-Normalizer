# Errors: test_real / hybrid

- rows: 394 · CER 0.0661 · WER 0.1950
- rows with any word error: 321
- share of all char edits from the worst 10 rows: **13.0%**; from the worst 10% (39 rows): **35.5%**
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
| missed | 400 | 399 | 0 | 0 | 1 |
| over_corrected | 378 | 376 | 0 | 2 | 0 |
| wrong_fix | 295 | 295 | 0 | 0 | 0 |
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
- 3× `hani` → gold `haani` / pred `hani`
- 2× `thee` → gold `thi` / pred `thee`
- 2× `wale` → gold `waale` / pred `wale`
- 2× `maqam` → gold `muqaam` / pred `maqam`
- 2× `hasil` → gold `haasil` / pred `hasil`
- 2× `yahya` → gold `yahyee` / pred `yahya`
- 2× `zat` → gold `zaat` / pred `zat`
- 2× `kyunkay` → gold `kyunke` / pred `kyunkay`
- 2× `pur` → gold `par` / pred `pur`
- 2× `tamam` → gold `tamaam` / pred `tamam`
- 2× `chote` → gold `chhote` / pred `chote`
- 2× `sahaara` → gold `sahara` / pred `sahaara`
- 2× `wali` → gold `walii` / pred `wali`
- 2× `hue` → gold `huye` / pred `hue`
- 2× `qatal` → gold `qatl` / pred `qatal`
- 2× `foton` → gold `photon` / pred `foton`
- 2× `hamara` → gold `humara` / pred `hamara`

### Top over_corrected (noisy → gold / pred)

- 6× `huye` → gold `huye` / pred `hue`
- 4× `bi` → gold `bi` / pred `bhi`
- 3× `main` → gold `main` / pred `mein`
- 3× `kiya` → gold `kiya` / pred `kya`
- 3× `abi` → gold `abi` / pred `abhi`
- 2× `raah` → gold `raah` / pred `raha`
- 2× `muashi` → gold `muashi` / pred `maashi`
- 2× `guzar` → gold `guzar` / pred `guzaar`
- 2× `jauhar` → gold `jauhar` / pred `johar`
- 2× `sire` → gold `sire` / pred `sira`
- 2× `toranto` → gold `toranto` / pred `toronto`
- 2× `maaloomaat` → gold `maaloomaat` / pred `maloomaat`
- 2× `mein` → gold `mein` / pred `main`
- 2× `chaandi` → gold `chaandi` / pred `chandhi`
- 2× `gend` → gold `gend` / pred `gand`
- 2× `sher` → gold `sher` / pred `sheri`
- 2× `chauhattar` → gold `chauhattar` / pred `chahttar`
- 2× `sonia` → gold `sonia` / pred `sunia`
- 2× `safar` → gold `safar` / pred `saafar`
- 2× `yahin` → gold `yahin` / pred `yahan`
- 2× `ghareeb` → gold `ghareeb` / pred `gharib`
- 2× `waal` → gold `waal` / pred `wal`
- 2× `aqeel` → gold `aqeel` / pred `aqil`
- 2× `kasafat` → gold `kasafat` / pred `kasfatt`
- 2× `tarteeb` → gold `tarteeb` / pred `tarbiyat`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 3× `falaahi` → gold `falahi` / pred `falamid`
- 2× `irtekaab` → gold `irtakaab` / pred `artekab`
- 2× `tahwaar` → gold `tehwar` / pred `tahwar`
- 2× `nai` → gold `nayi` / pred `nahi`
- 2× `talluq` → gold `taalluq` / pred `taaluq`
- 2× `maana` → gold `maani` / pred `maanah`
- 2× `he` → gold `hai` / pred `hi`
- 2× `baare` → gold `baray` / pred `bare`
- 2× `sehne` → gold `sahan` / pred `sehna`
- 2× `sultunate` → gold `saltanat` / pred `sultanat`
- 2× `unnis` → gold `anees` / pred `unis`
- 2× `ektis` → gold `ikattis` / pred `ekats`
- 2× `karkay` → gold `karke` / pred `kar ke`
- 1× `asmano` → gold `aasmanon` / pred `asmanon`
- 1× `winskon` → gold `waskonsan` / pred `winston`
- 1× `han` → gold `hin` / pred `haan`
- 1× `maslihaton` → gold `maslahathon` / pred `maslhoton`
- 1× `ilaawah` → gold `alawa` / pred `ilaaawah`
- 1× `kee taiyaari` → gold `tayari` / pred `teyaeeri`
- 1× `kee farahmi` → gold `faraahmi` / pred `farahmi`
- 1× `awaayil` → gold `avail` / pred `aawil`
- 1× `ter` → gold `teer` / pred `tar`
- 1× `aljamah` → gold `alajaamah` / pred `ajman`
- 1× `shshm` → gold `shashum` / pred `shaam`

## Worst 25 rows (by char edits)

**dk-002712** char_edits=38 CER=0.0909 WER=0.2361 tags=-
- noisy: `inhen do hazaar teen mein Balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talluq kakur qabeeley se hai aur un ke abao ajdaad Balochistan ke zila sob se hijrat karkay Peshawar aeye they lehaza taenati ke waqt balouch aur pshtonon ke mumkina aitraaz ko rafa karne ke liye sarkari taur par inhen Balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- gold:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur choonki un ka taalluq kakar qabile se hai aur un ke aabao ajdaad balochistan ke zila zob se hijrat karke peshawar aaye thay lihaaza tahaiynatee ke waqt baloch aur pashtunon ke mumkina aetaras ko rafaa karne ke liye sarkari taur par inhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaai gayi.`
- pred:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talaaq karkun qabeeley se hai aur un ke abao ajdaad balochistan ke zila soob se hijrat kar ke peshawar aaye they lehaza taenati ke waqt baluch aur pshtonon ke mamkinah aitaraaz ko rafaa karne ke liye sarkari taur par inhein balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- llm:   `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talaaq karkun qaabiliyay se hai aur un ke abao ajdaad balochistan ke zila soob se hijrat karke peshawar aaye thay lehaza taenati ke waqt baluch aur pshtonon ke mamkinah aitaraaz ko rafaa karne ke liye sarkari taur par inhein balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`

**dk-001975** char_edits=32 CER=0.0742 WER=0.2754 tags=-
- noisy: `Minhaj Welfare Foundation, tahreek Minhajul Quran ka falaahi idaarah hai, jis kee buniyaad 17 October 1989 mein rakhi gayi. Ye falaahi idaarah qudrati aafaat mein hangaami imdaadi sargarmiyon mein hissa lene ke alaawah mustaqil naueeyat ke falaahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon kee taaleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahaara jodon kee ijtemayi shadiyaan waghairah shaamil hain.`
- gold:  `minhaaj welfare foundation, tehreek minhaaj alquran ka falahi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falahi idaarah qudrati aafaat mein hungami imdaadi sargarmiyon mein hissa lene ke alawa mustaqil nauyiat ke falahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahara bachchon ki taleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahara jodon ki ijtemayee shadian waghaira shaamil hain.`
- pred:  `minhaj welfare foundation, tehreek minhajul quran ka falamid idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falamid idaarah qudrati aafat mein hangaami imdai adari sargarmiyon mein hissa lene ke alawa mustaqil naueeyat ke falamid mansoobah jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon ki taleem aur kafaalat ka mansoob aaghoosh gharib wa be sahaara jodon ki ijtemayi shadiyan waghaira shaamil hain.`
- llm:   `minhaj welfare foundation, tehreek minhajul quran ka falamid idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falamid idaarah qudrati aafat mein hangaami imdai adari sargarmiyon mein hissa lane ke alawa mustaqil naueeyat ke falamid mansoobah jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon ki taleem aur kafaalat ka mansoob aaghoosh gharib wa be sahaara jodon ki ijtemayi shadiyan waghaira shaamil hain.`

**dk-002918** char_edits=32 CER=0.0994 WER=0.2459 tags=-
- noisy: `jab khitti simt dugni ho jati hai, to tawanai ki kasafat aath gina se kam hoti hai; asheaie tawanai ki kasafat is se bhi ziyada is waqt kam hoti hai jab kaayenaat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateejay mein foton ke muntashir honay ke ilawa hota hai.`
- gold:  `jab khatee simt dugni ho jati hai, to tawanai ki kasafat aath guna se kam hoti hai; ahsayayi tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phailti hai kyunke har photon ka tole mauj khainchta (surkh mantaqli ki taraf ho jata) hai, yeh phelao ke nateeje mein photon ke muntashar hone ke alawa hota hai.`
- pred:  `jab khitte simt dugni ho jati hai, to tawanai ki kasfatt aath ginah se kam hoti hai; ashae tawanai ki kasfatt is se bhi zyada is waqt kam hoti hai jab kayenat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateeje mein foton ke muntasheer hone ke ilawa hota hai.`
- llm:   `jab khitte simt dugni ho jati hai, to tawanai ki kasfatt aath ginah se kam hoti hai; ashae tawanai ki kasfatt is se bhi zyada is waqt kam hoti hai jab kayenat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateeje mein foton ke muntasheer hone ke alawa hota hai.`

**dk-001325** char_edits=29 CER=0.0915 WER=0.2 tags=-
- noisy: `web safhaat per talaash wale box aam taur per saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawaal mein dakhil karne ki ijazat di jaati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya ziyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- gold:  `web safhaat par talaash waale books aam taur par saarfeen ko web talaash ke engine server side screept mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka ddaita bees in andrajat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- pred:  `web safhaat par talaash wale box aam taur par sarfain ko web talaash ke engine server side script mein jama karne ke liye ek sawal mein dakhil karne ki ijazat di jati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya zyada saarif ke matlab alfaaz ki tehqeeq hoti hai.`
- llm:   `wein safhaat par talaash waale box aam taur par sarfain ko wein talaash ke engine server side script mein jama karne ke liye aik sawal mein dakhil karne ki ijazat di jati hai, jahan aik index ka data base in inderaajaat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlab alfaaz ki tehqeeq hoti hai.`

**dk-000658** char_edits=28 CER=0.0559 WER=0.172 tags=-
- noisy: `band road ke rihaishi Habib Ullah aur Mohammad Akram ne bataya ke hamare ghar ke qareeb raat hote hi Plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki ham sab ko khaansi, damma aur jild kee beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain ham ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- gold:  `band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalna shuroo ho jata hai jis se saans lena bhi dobhar hota hai jabke hum sab ko khansi, dama aur jild ki beemariyan - la haq hain, unho ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gaisein nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwasten den ke aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- pred:  `band road ke rihaishi habib ullah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalaanah shuroo ho jata hai jis se saans lena bhi doobhaar hota hai jabke hum sab ko khasani, damma aur jild ki beemariyan la-haq hain, unhon ne bataya ki is ilaqa mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain hum ne mutadid baar mutalliqa idaaron ko darkhwastatein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- llm:   `band road ke rihaishi habib ala huwa aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalaanah shuroo ho jata hai jis se saans lena bhi doobhaar hota hai jabke hum sab ko khasani, damma aur jild ki beemariyan - la haq hain, unhon ne bataya ke is ilaqa mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain hum ne mutadid baar mutalliqa idaaron ko darkhwastatein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`

**dk-003586** char_edits=27 CER=0.09 WER=0.3 tags=-
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- pred:  `aur afail hasana mein log us ke naqshe qadam par chalte hain isi maanah ki taraf ishaarah karte hue ali ibn abhi talib ne farmaya ke ulama tha qaim baaqi rahen ge agarche un ki shakhsiyateen is duniya se faana ho jati hain lekin un ke aasaar logon ke dilon par baaqi rahte hain haabri ki jama ahbar aati hai.`
- llm:   `aur afail hasana mein log us ke naqshe qadam par chalte hain isi maanah ki taraf ishaarah karte huye ali ibn abi talib ne farmaya ke alami tha qaim baqat rahen ge agarchaun un ki shakhsiyateen is duniya se faana ho jati hain lekin un ke aasaar logon ke dilon par baqi rahte hain haabri ki jama ahbar aati hai.`

**dk-000114** char_edits=26 CER=0.1625 WER=0.3929 tags=-
- noisy: `ilaawah azeen chari sadkon kee taameer, jang ke dauraan khemon kee tanseeb, khaane kee taiyaari aur faujion ko tibbi imdaad kee farahmi ke farayiz bhi anjaam deti thee.`
- gold:  `alawa azeen chari sadkon ki taameer, jung ke dauraan khemon ki tanseeb, khaane ki tayari aur faujiyon ko tibbi imdaad ki faraahmi ke faraiz bhi anjaam deti thi.`
- pred:  `ilaaawah aazeen chaarai sadkon ki tamaam, jang ke dauraan khonon ki tanseeb, khaane ki teyaeeri aur faujion ko tibbi amaadid ki farahmi ke faraiz bhi anjaam deti thee.`
- llm:   `ilaaawah aazeen chaarai sadkon ki tamaam, jung ke dauraan khonon ki tanseeb, khaane ki teyaeeri aur faujion ko tibbi amaadid ki farahmi ke faraiz bhi anjaam deti thi.`

**dk-000801** char_edits=26 CER=0.0758 WER=0.2063 tags=-
- noisy: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ney tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- gold:  `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aitarazat kiye aur is ko badalna chahaa kyunke is mein islami jazbaat numaya thay lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun astaqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- pred:  `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to la-deeni nazaam ke haami anasir ne tarane par sakht aatarzat kiye aur is ko badalna chahein kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamul maqboliat ke bas yeh koshish kamyaab na ho saki aur yun istilaal marasi aaj bhi turkey ka qaumi tareenah hai.`
- llm:   `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aatarzat kiye aur is ko badalna chahein kyunkay is mein islami jazbaat numaya thay lekin is tarane ki ghair mamul maqboliat ke bas yeh koshish kamyaab na ho saki aur yun istilaal marasi aaj bhi turkey ka qaumi tareenah hai.`

**dk-001314** char_edits=25 CER=0.2212 WER=0.4286 tags=-
- noisy: `un ki bivi, parneet kor rukne parliman aur san 2009AD se 2014AD tak wazeere mamlakat baraye umoore kharja raheen.`
- gold:  `un ki biwi, parneet core rukn parliman aur 2009 san ad se 2014 ad tak wazeer mumlikat baraye umoor kharja raheen.`
- pred:  `un ki biwi, parineet kor ruknay parliman aur san 2009AD se 2014AD tak wazeer mamlakaat baraye amoomar kharja raheen.`
- llm:   `un ki biwi, parineet kor ruknay parliman aur san 2009 ad se 2014 ad tak wazeer mamlakaat baraye amoomar kharja raheen.`

**dk-001443** char_edits=25 CER=0.122 WER=0.3514 tags=-
- noisy: `hukoomati mahakmon mein Publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bada hissa hazam kar jaate hain.`
- gold:  `hukumati mahkamo mein public ke tax ka paisa jo mukhtalif taraqiyati, falahi aur islaahi kamon ke liye mukhtas hota hai is ke zimmedaaraan khirad burd kar ke is fund ka aik bara hissa hazam kar jaate hain.`
- pred:  `hukumati mahakmon mein publich ke tax ka paise jo mukhtalif taraqqiati, falihi aur islaahi kaamon ke liye makhtas hota hai is ke zamindar aane khurd burd kar ke is fund ka ek bara hissa haazam kar jaye hain.`
- llm:   `hukumati mahakmon mein publich ke taqseem ka paise jo mukhtalif taraqqiati, falihi aur islaahi kaamon ke liye makhtas hota hai is ke zamindar ane khurd burd kar ke is fund ka aik bara hissa haazam kar jaye hain.`

**dk-002305** char_edits=25 CER=0.1121 WER=0.2927 tags=-
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- pred:  `65 is dauraan mein sikhon ko kadi azmaaishon se guzarana pada, un ke pur-aman muzaahiron aur be gunaah zaaireen par laathiyan barsiyaa gayin, hawala zindan kiya gaya aur un ki bohat se ibadat gahon par hamla bhi kiye gaye.`
- llm:   `65 is dauraan mein sikhon ko kadi azmaaishon se guzarana pada, un ke - pur aman muzaahiron aur be gunaah zaaireen par laathiyan barsiyaa geen, hawala zindan kiya gaya aur un ki bohat se ibadat gahon par hamla bhi kiye gaye.`

**dk-000723** char_edits=23 CER=0.1494 WER=0.4815 tags=-
- noisy: `darmiyani tabqe ki badhti huyi taadad ke bais kai nai buland o baala imaraat o rihaishi mansube sheher aur gird o nawah main taamir kiye gaye hen.`
- gold:  `darmiyane tabqe ki badhti hui tadaad ke baais kayi nayi buland wa baala emarat wa rihaishi mansoobe shahar aur gird wa nawaah mein taameer kiye gaye hain.`
- pred:  `darmiyani tabqe ki badhti hui tadaad ke bas kai nahi buland o bala imraat o rihaisi mansoobe shahar aur gir o tonawah mein tamir kiye gaye hain.`
- llm:   `darmiyani tabqe ki badhti hui tadaad ke bas kai nayi buland wa bala imraat wa rihaisi mansoobe shahar aur gir d tonawah mein tamir kiye gaye hain.`

**dk-000282** char_edits=21 CER=0.0654 WER=0.1884 tags=-
- noisy: `jis ke ba-as insaan apne nafs par qabu paa leta hai aur Khuda ke hukum kee izzat aur azmat us ke dil mein aisi jaaguzeen ho jaati hai ki koi jazba is par ghalib nahin aata aur ye zaahir hai ki ek Musalman Kuda ke hukum kee wajah se haraam naajaayez aur gandi aadatein chhod de ga aur un ke irtekaab kee kabhi jurrat na kare ga.`
- gold:  `jis ke - ba as insaan apne nafs par qabu paa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaagazen ho jati hai ke koi jazba is par ghalib nahi aata aur yeh zaahir hai ke aik musalman khuda ke hukum ki wajah se haram najaiz aur gandi aadatein chhod de ga aur un ke irtakaab ki kabhi jurat na kare ga.`
- pred:  `jis ke ba-as insaan apne nafs par qabu pa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaagazeen ho jati hai ki koi jazba is par ghalib nahi aata aur yeh zaahir hai ki ek musalman kuda ke hukum ki wajah se haaram naajayeza aur gandi aadatein chhod de ga aur un ke artekab ki kabhi jurrat na kare ga.`
- llm:   `jis ke - ba as insaan apne nafs par qabu pa leta hai aur khuda ke hukum ki izzat aur azmat us ke dil mein aisi jaagazeen ho jati hai ke koi jazba is par ghulam nahi aata aur yeh zaahir hai ke aik musalman kuda ke hukum ki wajah se haaram naajayeza aur gandi aadatein chhod de ga aur un ke artekab ki kabhi juraat na kare ga.`

**dk-000791** char_edits=21 CER=0.0981 WER=0.24 tags=-
- noisy: `us pak zat ki qasam jis ke qabze main meri jan he agar main us ko dekh lun to us waqt tak us se juda na hun ga jab tak ke wo mar na jaye ya main shaheed na ho jaun" ittifaq se abujahal ka guzar samne se hua.`
- gold:  `us pak zaat ki qism jis ke qabze mein meri jaan hai agar mein us ko dekh lon to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya mein shaheed na ho jaon " ittefaaq se abujahal ka guzar saamne se hua.`
- pred:  `us pak zat ki qaasm jis ke qabz mein meri jaan hai agar main us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shahid na ho jaun" atifqa se abujahal ka guzaar samne se hua.`
- llm:   `us pak zat ki qaasm jis ke qabz mein meri jaan hai agar mein us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shahid na ho jaun " atifqa se abujahal ka guzaar samne se hua.`

**dk-002425** char_edits=20 CER=0.102 WER=0.2727 tags=-
- noisy: `sunn 2007 mein unhon ne Ladli luxmi Yujana, kannyadaan Yujana aur bachhiyon ko paida hotay hi qatal kardainay se bachao ke liye zanani suraksha Yujana jaisay mansoobay riyasat mein muta-arif kiye.`
- gold:  `san 2007 mein unhon ne ladli lakshmi yujana, kannyadaan yujana aur bachchiyon ko paida hote hi qatl kardainay se bachao ke liye zanani suraksha yujana jaise mansoobe riyasat mein - mat aarif kiye.`
- pred:  `sun 2007 mein unhon ne ladli luxmi yujana, kanyadan yujana aur bachchiyon ko paida hote hi qatal kardainay se bachao ke liye zanani suraksha yujana jaise mansoob riyaasat mein muta-arif kiye.`
- llm:   `sun 2007 mein unhon ne ladli luxmi yujana, kanyadan yujana aur bachchiyon ko paida hote hi qatl kar dainay se bachao ke liye zanani suraksha yujana jaise mansoob riyaasat mein mutaarif kiye.`

**dk-002881** char_edits=20 CER=0.1802 WER=0.1667 tags=-
- noisy: `doosri taraf Mahmood Ghaznavi ke do hamlon mein Multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- gold:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sehwan tak phaili khiramathah hukumat khatam ho gayi.`
- pred:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sihon tak pehle qaramta hukumat khatam ho gayi.`
- llm:   `doosri taraf mahmood ghaznavi ke do hamlon mein multan se shahin tak pahle qaramta hukumat khatam ho gayi.`

**dk-000898** char_edits=19 CER=0.0979 WER=0.3514 tags=-
- noisy: `jigar ki is istaqlabi faaliyat ki wajah se is ko bahut se androoni aur bairooni keemiyai marakkabaat se waasta padta hai jo agar aetdaal se hat jayein to imraziyaat-e-jigar ka sabab bante hain.`
- gold:  `jigar ki is istaqlabi faaliyat ki wajah se is ko bohat se andruni aur berooni kimiyayi markabaat se waastah parta hai jo agar aetadaal se hat jayen to imraziyaat - - e jigar ka sabab bante hain.`
- pred:  `jigar ki is isteqlabei faaliyat ki wajah se is ko bohat se androni aur berooni keemiyai marakabaat se waastaa padta hai jo agar atdal se hat jayein to imraziyaaat-e-jigar ka sabab bante hain.`
- llm:   `jigar ki is isteqlabei faaliyat ki wajah se is ko bohat se androni aur berooni qaimayi marakabaat se waastaa padta hai jo agar atdal se hat jayein to imraziyaaat - - e jigar ka sabab baante hain.`

**dk-000978** char_edits=19 CER=0.2043 WER=0.4444 tags=-
- noisy: `is ka awwalin edition kolkata se 1811AD main aur dusra lucknow se 1868AD main shaaye hua.`
- gold:  `is ka awwaleen edition calcutta se 1811 ad main aur doosra lucknow se 1868 ad main shaya hua.`
- pred:  `is ka awalin edition kolkata se 1811AD mein aur doosra lucknow se 1868AD mein shaya hua.`
- llm:   `is ka awalin edition kolkata se 1811 ad mein aur doosra lucknow se 1868 ad mein shaya hua.`

**dk-001667** char_edits=19 CER=0.0518 WER=0.1667 tags=-
- noisy: `aur agar yeh soorat-e haal aisi hi rahi to aindah das saloon ke baad tamam khitta alouda ho jaye ga aur qoum kahr fard kisi nah kisi bemari mein mubtala ho jaye ga aur aik aisa ghambeer masla bin jaye ga ke jis ki rokkk thaam bahut mushkil ho jaye gi magar mutaliqa sarkari idaray qawaneen honay ke bawajood is ki bandish ke liye kayi munasib iqdamaat nah kar sakay.`
- gold:  `aur agar yeh soorat - e haal aisi hi rahi to aindah das saloon ke baad tamaam khitta aaloodah ho jaye ga aur qaum kahir fard kisi na kisi beemari mein mubtala ho jaye ga aur aik aisa ghambeer maslah bin jaye ga ke jis ki rok thaam bohat mushkil ho jaye gi magar mutaliqa sarkari idare qawanin hone ke bawajood is ki bandish ke liye kayi munasib iqdaamaat na kar sake.`
- pred:  `aur agar yeh soorat-e haal aisi hi rahi to indah das saloon ke baad tamam khitta alouda ho jaye ga aur qaum khar fair kisi na kisi beemari mein mubtala ho jaye ga aur aik aisa ghambeer masla bin jaye ga ke jis ki rok thaam bohat mushkil ho jaye gi magar mutaalliq sarkari idare qawanin hone ke bawajood is ki bandish ke liye kayi munasib iqdaamat nahi kar sake.`
- llm:   `aur agar yeh soorat - - e haal aisi hi rahi to indah das saloon ke baad tamaam khitta alouda ho jaye ga aur qaum khar fair kisi na kisi beemari mein mubtala ho jaye ga aur aik aisa ghambeer masla bin jaye ga ke jis ki rookthaam bohat mushkil ho jaye gi magar mutaalliq sarkari idare qawanin hone ke bawajood is ki bandish ke liye kayi munasib iqdaamat nahi kar sake.`

**dk-002860** char_edits=19 CER=0.0731 WER=0.32 tags=-
- noisy: `is terah muslim bin Aqeel ko girftaar karne ke liye Abdul Allah bin Ziyad ki sipahh ney Hani ke ghar par chhapa mara magar muslim bin Aqeel ko na paske aur Hani ko girftar karkay lejane ke baad naam nihaad adalati karwai ke baad hani ko qatal kar diya gaya.`
- gold:  `is tarah muslim bin aqeel ko giraftaar karne ke liye abdul allah bin ziyad ki sipah ne haani ke ghar par chhapa maara magar muslim bin aqeel ko na paske aur haani ko giraftaar karke lejane ke baad naam nihaad adalati karwai ke baad haani ko qatl kar diya gaya.`
- pred:  `is tarah muslim bin aqil ko girftaar karne ke liye abdul allah bin ziyad ki sipahi ne hani ke ghar par chhap maara magar muslim bin aqil ko na paske aur hani ko girftaar kar ke lajane ke baad naam nihad adaliyat karwayi ke baad hani ko qatal kar diya gaya.`
- llm:   `is tarah muslim bin aqil ko girftaar karne ke liye abdul allah bin ziyad ki sipahi ne hani ke ghar par chhap maara magar muslim bin aqil ko na paske aur hani ko girftaar kar ke lajane ke baad naam nihad adaliyat karwayi ke baad hani ko qatl kar diya gaya.`

**dk-001125** char_edits=18 CER=0.0636 WER=0.1579 tags=-
- noisy: `jo tarikhi tafsilaat uper darj ki gai hen un ko nigah main rakh kar sure feel par ghor kiya jaye to ye baat achchi tarah samajh main aa jati he ke is surat main is qadr ikhtisar ke saath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun iktifa kiya gaya he.`
- gold:  `jo taareekhi tafsilat oopar darj ki gayi hain un ko nigaah mein rakh kar sure fail par ghor kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is surat mein is qadar akhtasaar ke sath sirf ashaab alfeel par allah taala ke azab ka zikr kar dene par kyun iktefa kiya gaya hai.`
- pred:  `jo tarikh tafsilat upar darj ki gayi hain un ko nigaah mein rakh kar sure feel par ghar kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is soorat mein is qadar ikhtisaar ke sath sirf ashaal feel par allah taala ke azab ka zikr kar dene par kyun ektifa kiya gaya hai.`

**dk-002089** char_edits=18 CER=0.125 WER=0.2308 tags=-
- noisy: `sehne khas ke anduruni janib bhi sange marmar lagaya gaya he jabke sehne khas main chote qaleen numa musalla farsh ke andar hi banaye gaye hen.`
- gold:  `sahan khas ke andruni janib bhi sang marmar lagaya gaya hai jabke sahan khas mein chhote qaleen numa musalla farsh ke andar hi banaye gaye hain.`
- pred:  `sehna khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehna khas mein chote qaleen numa masla farsh ke andar hi banaye gaye hain.`
- llm:   `sehna khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehna khas mein chota qaleen numa masla farsh ke andar hi banaye gaye hain.`

**dk-000105** char_edits=16 CER=0.1231 WER=0.2917 tags=-
- noisy: `han suraj ki pooja karte the, is liye un ko siyasi maslihaton ke paise nazar shiv maharaj ko apnaane main koi dushwari nahi hui.`
- gold:  `hin sooraj ki pooja karte thay, is liye un ko siyasi maslahathon ke pesh nazar shiv maharaj ko apnaane mein koi dushwari nahi hui.`
- pred:  `haan suraj ki pooja karte the, is liye un ko siyasi maslhoton ke paise nazar shiv maharaj ko apne aane mein koi dushwari nahi hui.`
- llm:   `haan suraj ki pooja karte thay, is liye un ko siyasi maslhoton ke paise nazar shiv maharaj ko apne ane mein koi dushwari nahi hui.`

**dk-000459** char_edits=16 CER=0.0994 WER=0.2759 tags=-
- noisy: `shadi ki ye ajeeb o gharib rasm taqriban yanka (geing) aur nauer qabail ke saath makhsus he, agar cheke is tarah ki kuch shadiyan france main bhi hui hen.`
- gold:  `shadi ki yeh ajeeb wa ghareeb rasmul taqriban yanka (geing) aur nauer qabail ke sath makhsoos hai, agar cheke is tarah ki kuch shadiyan france mein bhi hui hain.`
- pred:  `shadi ki yeh ajeeb o ghairi rasm taqriban yankay (ging) aur nauer qable ke sath makhsus hai, agar cheeke is tarah ki kuch shadiyan france mein bhi hui hain.`
- llm:   `shadi ki yeh ajeeb wa ghairi rasm taqriban yankay (ging) aur nauer qable ke sath makhsus hai, agar cheeke is tarah ki kuch shadiyan france mein bhi hui hain.`

**dk-000473** char_edits=16 CER=0.5333 WER=0.8333 tags=-
- noisy: `simtiya (tabi'iyyat o hindsa)`
- gold:  `samate (' tabiee at wa hindsa)`
- pred:  `simtiya (tabeeyaat o hindsa)`
- llm:   `simtiya (tabeeyaat wa hindsa)`

## vs rules: 103 rows better, 181 rows worse, 110 equal

### Largest regressions vs rules (top 25)

**dk-000114** +14 char edits
- noisy: `ilaawah azeen chari sadkon kee taameer, jang ke dauraan khemon kee tanseeb, khaane kee taiyaari aur faujion ko tibbi imdaad kee farahmi ke farayiz bhi anjaam deti thee.`
- gold:  `alawa azeen chari sadkon ki taameer, jung ke dauraan khemon ki tanseeb, khaane ki tayari aur faujiyon ko tibbi imdaad ki faraahmi ke faraiz bhi anjaam deti thi.`
- rules: `ilaawah azeen chari sadkon ki taameer, jang ke dauraan khemon ki tanseeb, khaane ki taiyaari aur faujion ko tibbi imdaad ki farahmi ke farayiz bhi anjaam deti thee.`
- hybrid: `ilaaawah aazeen chaarai sadkon ki tamaam, jang ke dauraan khonon ki tanseeb, khaane ki teyaeeri aur faujion ko tibbi amaadid ki farahmi ke faraiz bhi anjaam deti thee.`

**dk-003089** +12 char edits
- noisy: `agar hum is tariqa se taash ke patton ko tarteeb lagana chaahte hain to pehle ye maloom karein ge ke woh pehle hi tarteeb mein hain ya nahin.`
- gold:  `agar hum is tareeqa se taash ke patto ko tarteeb lagana chahte hain to pehle yeh maloom karein ge ke woh pehle hi tarteeb mein hain ya nahi.`
- rules: `agar hum is tariqa se taash ke patton ko tarteeb lagana chaahte hain to pehle yeh maloom karein ge ke woh pehle hi tarteeb mein hain ya nahi.`
- hybrid: `agar hum is tareeqa se taash ke patton ko tarbiyat lagana chahte hain to pehle yeh maaloom karein ge ke woh pehle hi tarbiyat mein hain ya nahi.`

**dk-000801** +11 char edits
- noisy: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ney tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- gold:  `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aitarazat kiye aur is ko badalna chahaa kyunke is mein islami jazbaat numaya thay lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun astaqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- rules: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ne tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- hybrid: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to la-deeni nazaam ke haami anasir ne tarane par sakht aatarzat kiye aur is ko badalna chahein kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamul maqboliat ke bas yeh koshish kamyaab na ho saki aur yun istilaal marasi aaj bhi turkey ka qaumi tareenah hai.`

**dk-003586** +11 char edits
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- rules: `aur afaale hasana mein log us ke naqshe qadam par chalte hain isi maana ki taraf ishara karte hue ali ibne abhi talib ne farmaya ke ulama tha qayamat baaqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baaqi rehte hain hibr ki jama ahbar aati hai.`
- hybrid: `aur afail hasana mein log us ke naqshe qadam par chalte hain isi maanah ki taraf ishaarah karte hue ali ibn abhi talib ne farmaya ke ulama tha qaim baaqi rahen ge agarche un ki shakhsiyateen is duniya se faana ho jati hain lekin un ke aasaar logon ke dilon par baaqi rahte hain haabri ki jama ahbar aati hai.`

**dk-000791** +10 char edits
- noisy: `us pak zat ki qasam jis ke qabze main meri jan he agar main us ko dekh lun to us waqt tak us se juda na hun ga jab tak ke wo mar na jaye ya main shaheed na ho jaun" ittifaq se abujahal ka guzar samne se hua.`
- gold:  `us pak zaat ki qism jis ke qabze mein meri jaan hai agar mein us ko dekh lon to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya mein shaheed na ho jaon " ittefaaq se abujahal ka guzar saamne se hua.`
- rules: `us pak zat ki qasam jis ke qabze mein meri jaan hai agar main us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shaheed na ho jaun" ittifaq se abujahal ka guzar samne se hua.`
- hybrid: `us pak zat ki qaasm jis ke qabz mein meri jaan hai agar main us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shahid na ho jaun" atifqa se abujahal ka guzaar samne se hua.`

**dk-001443** +10 char edits
- noisy: `hukoomati mahakmon mein Publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bada hissa hazam kar jaate hain.`
- gold:  `hukumati mahkamo mein public ke tax ka paisa jo mukhtalif taraqiyati, falahi aur islaahi kamon ke liye mukhtas hota hai is ke zimmedaaraan khirad burd kar ke is fund ka aik bara hissa hazam kar jaate hain.`
- rules: `hukoomati mahakmon mein publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bara hissa hazam kar jaate hain.`
- hybrid: `hukumati mahakmon mein publich ke tax ka paise jo mukhtalif taraqqiati, falihi aur islaahi kaamon ke liye makhtas hota hai is ke zamindar aane khurd burd kar ke is fund ka ek bara hissa haazam kar jaye hain.`

**dk-002885** +10 char edits
- noisy: `Keni Sogimori kee taraf se tashkeel diya gaya, ye sab se pahle video games pokemon red aur blue aur in kee tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, Spenof unwaanaat aur saath saath harkat pazeeree ke muwaafiqat mein shaya hua.`
- gold:  `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein franchise ke mukhtalif saman, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- rules: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- hybrid: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tartibon mein shaya hua aur baad mein frenchise ke mukhtalif saamna, spenof unwaanaat aur sath sath harkat pazeeray ke maufqat mein shaya hua.`

**dk-001050** +9 char edits
- noisy: `yeh shakhs pista qad tha usay is wajah se zul-khuwaizara kaha jata tha, yeh is ka laqab tha is ka talluq arab ka mashhoor qabeela banu-tameem se hai yeh munafiq tha.`
- gold:  `yeh shakhs pista qad tha use is wajah se - zul khuwaizara kaha jata tha, yeh is ka laqab tha is ka taalluq arab ka mashhoor qabeela - banu tameem se hai yeh munafiq tha.`
- rules: `yeh shakhs pista qad tha use is wajah se zul-khuwaizara kaha jata tha, yeh is ka laqab tha is ka talluq arab ka mashhoor qabeela banu-tameem se hai yeh munafiq tha.`
- hybrid: `yeh shakhs pista qad tha use is wajah se zul-alkhwazarah kaha jata tha, yeh is ka laqab tha is ka taaluq arabi ka mashhoor qabeela banu-taimam se hai yeh munafiq tha.`

**dk-002089** +9 char edits
- noisy: `sehne khas ke anduruni janib bhi sange marmar lagaya gaya he jabke sehne khas main chote qaleen numa musalla farsh ke andar hi banaye gaye hen.`
- gold:  `sahan khas ke andruni janib bhi sang marmar lagaya gaya hai jabke sahan khas mein chhote qaleen numa musalla farsh ke andar hi banaye gaye hain.`
- rules: `sehne khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehne khas mein chote qaleen numa musalla farsh ke andar hi banaye gaye hain.`
- hybrid: `sehna khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehna khas mein chote qaleen numa masla farsh ke andar hi banaye gaye hain.`

**dk-000459** +8 char edits
- noisy: `shadi ki ye ajeeb o gharib rasm taqriban yanka (geing) aur nauer qabail ke saath makhsus he, agar cheke is tarah ki kuch shadiyan france main bhi hui hen.`
- gold:  `shadi ki yeh ajeeb wa ghareeb rasmul taqriban yanka (geing) aur nauer qabail ke sath makhsoos hai, agar cheke is tarah ki kuch shadiyan france mein bhi hui hain.`
- rules: `shadi ki yeh ajeeb o gharib rasm taqriban yanka (geing) aur nauer qabail ke sath makhsus hai, agar cheke is tarah ki kuch shadiyan france mein bhi hui hain.`
- hybrid: `shadi ki yeh ajeeb o ghairi rasm taqriban yankay (ging) aur nauer qable ke sath makhsus hai, agar cheeke is tarah ki kuch shadiyan france mein bhi hui hain.`

**dk-000679** +8 char edits
- noisy: `1830AD main dil bardashta ho kar mutaafi ho gaya aur baqiya zindagi badi usrat main guzari.`
- gold:  `1830 ad main dil bardashta ho kar mustafi ho gaya aur baqiya zindagi badi usrat mein guzari.`
- rules: `1830AD mein dil bardashta ho kar mutaafi ho gaya aur baqiya zindagi badi usrat mein guzari.`
- hybrid: `1830AD mein dil bardashtah ho kar mutaafiyat ho gaya aur baqaida zindagi badi usrat mein guzarayi.`

**dk-002090** +8 char edits
- noisy: `farsi, arabic aur urdu zabaan se kaafi waaqfiyat paida karli.`
- gold:  `farsi, arabi aur urdu zabaan se kaafi waaqfiyat paida karli.`
- rules: `farsi, arabic aur urdu zabaan se kaafi waaqfiyat paida karli.`
- hybrid: `farsi, arabi aur urdu zabaan se kaafi waqeyefat paida kareel.`

**dk-002305** +8 char edits
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- rules: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un ki bohat se ibaadat gaahon par hamle bhi kiye gaye.`
- hybrid: `65 is dauraan mein sikhon ko kadi azmaaishon se guzarana pada, un ke pur-aman muzaahiron aur be gunaah zaaireen par laathiyan barsiyaa gayin, hawala zindan kiya gaya aur un ki bohat se ibadat gahon par hamla bhi kiye gaye.`

**dk-002860** +8 char edits
- noisy: `is terah muslim bin Aqeel ko girftaar karne ke liye Abdul Allah bin Ziyad ki sipahh ney Hani ke ghar par chhapa mara magar muslim bin Aqeel ko na paske aur Hani ko girftar karkay lejane ke baad naam nihaad adalati karwai ke baad hani ko qatal kar diya gaya.`
- gold:  `is tarah muslim bin aqeel ko giraftaar karne ke liye abdul allah bin ziyad ki sipah ne haani ke ghar par chhapa maara magar muslim bin aqeel ko na paske aur haani ko giraftaar karke lejane ke baad naam nihaad adalati karwai ke baad haani ko qatl kar diya gaya.`
- rules: `is terah muslim bin aqeel ko girftaar karne ke liye abdul allah bin ziyad ki sipahh ne hani ke ghar par chhapa mara magar muslim bin aqeel ko na paske aur hani ko girftar kar ke lejane ke baad naam nihaad adalati karwai ke baad hani ko qatal kar diya gaya.`
- hybrid: `is tarah muslim bin aqil ko girftaar karne ke liye abdul allah bin ziyad ki sipahi ne hani ke ghar par chhap maara magar muslim bin aqil ko na paske aur hani ko girftaar kar ke lajane ke baad naam nihad adaliyat karwayi ke baad hani ko qatal kar diya gaya.`

**dk-000180** +7 char edits
- noisy: `Abdul Haleem Sharar, guzishta Lucknow - Mashriqi tamaddun ka aakhiri namoona, safha 119, Naseem Book Depot, 1974`
- gold:  `abdul alhalim sharar, guzashta lucknow - mashriqi tamaddun ka aakhri namoona, safha 119, naseem book depo, 1974`
- rules: `abdul haleem sharar, guzashta lucknow - mashriqi tamaddun ka aakhiri namoona, safha 119, naseem book depot, 1974`
- hybrid: `abdul haleem sharar, guzashta lucknow - mashriq tamaudan ka aakhiri namaa, safha 119, naseem book depot, 1974`

**dk-002417** +7 char edits
- noisy: `sunehre uqab ko sarkari parinde ka darja diya jata he.`
- gold:  `sunharey akhab ko sarkari parinde ka darja diya jata hai.`
- rules: `sunehre uqab ko sarkari parinde ka darja diya jata hai.`
- hybrid: `suneer uqab ko sarkari pardah ka daura diya jata hai.`

**dk-003842** +7 char edits
- noisy: `Allah Taala ne phir Hazrat Adam alaihissalaam kee zindagi ke khala ko khatam karne ke liye un kee pasli kee haddi se un kee saathi yaani bi bi Hawwa ko paida kiya.`
- gold:  `allah taala ne phir hazrat adam alaihissalaam ki zindagi ke khalaa ko khatam karne ke liye un ki pasli ki haddi se un ki saathi yaani bi bi hawaa ko paida kiya.`
- rules: `allah taala ne phir hazrat adam alaihissalaam ki zindagi ke khala ko khatam karne ke liye un ki pasli ki haddi se un ki saathi yaani bhi bhi hawwa ko paida kya.`
- hybrid: `allah taala ne phir hazrat adam alaihissalaam ki zindagi ke khala ko khaatma karne ke liye un ki pasli ki hadi se un ki sathiyi yaani bhi bhi hawwa ko paida kya.`

**dk-000244** +6 char edits
- noisy: `garzeen Gilgit Baltistan mein khwaar zabaan wa saqaafat kee awwaleen kitaab hai.`
- gold:  `garzeen gilgit baltistan mein khoaar zabaan wa saqafat ki awwaleen kitaab hai.`
- rules: `garzeen gilgit baltistan mein khwaar zabaan wa saqaafat ki awwaleen kitaab hai.`
- hybrid: `garzain gilgit balistan mein khaaar zabaan wa saqafat ki aawlein kitaab hai.`

**dk-000369** +6 char edits
- noisy: `wo us zamane ki khud gharazi aur nakhwat ko apne tajrube ke aayine main akasi karte huye farmate hen:`
- gold:  `woh us zamane ki khud garzi aur nakhwat ko apne tajurbe ke aaiyene mein akasi karte huye farmaate hain:`
- rules: `woh us zamane ki khud gharazi aur nakhwat ko apne tajrube ke aayine mein akasi karte hue farmate hain:`
- hybrid: `woh us zamane ki khud gharazi aur nakhwat ko apne tajrubah ke aayin mein akasi karte hue farmayein hain:`

**dk-000407** +6 char edits
- noisy: `isi tarah zimni kirdaaron mein Asfandyar, Munwa, Aurat, Saheliyaan shaamil hain.`
- gold:  `isi tarah zamni kirdaaron mein asfandyar, manwa, aurat, saheliyaan shaamil hain.`
- rules: `isi tarah zimni kirdaaron mein asfandyar, munwa, aurat, saheliyaan shaamil hain.`
- hybrid: `isi tarah zimni kirdaaron mein asfandar, munawwaa, aurat, saheliyan shaamil hain.`

**dk-000658** +6 char edits
- noisy: `band road ke rihaishi Habib Ullah aur Mohammad Akram ne bataya ke hamare ghar ke qareeb raat hote hi Plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki ham sab ko khaansi, damma aur jild kee beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain ham ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- gold:  `band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalna shuroo ho jata hai jis se saans lena bhi dobhar hota hai jabke hum sab ko khansi, dama aur jild ki beemariyan - la haq hain, unho ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gaisein nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwasten den ke aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- rules: `band road ke rihaishi habib ullah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki hum sab ko khaansi, damma aur jild ki beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain hum ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- hybrid: `band road ke rihaishi habib ullah aur mohammad akram ne bataya ke hamare ghar ke qareeb raat hote hi plastic jalaanah shuroo ho jata hai jis se saans lena bhi doobhaar hota hai jabke hum sab ko khasani, damma aur jild ki beemariyan la-haq hain, unhon ne bataya ki is ilaqa mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain hum ne mutadid baar mutalliqa idaaron ko darkhwastatein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`

**dk-000720** +6 char edits
- noisy: `Ab unhein apne Khudawand Khuda se behtar taur par aashna hone kee zaroorat thi.`
- gold:  `ab unhein apne khudawand khuda se behtar taur par aashna hone ke zaroorat thi.`
- rules: `ab unhein apne khudawand khuda se behtar taur par aashna hone ki zaroorat thi.`
- hybrid: `ab unhein apne khudwanda khuda se behtar taur par ashaanah hone ki zaroorat thi.`

**dk-001067** +6 char edits
- noisy: `woh log jin ke mufadaat puraane nazaam se wabasta the tashadud per utar aaye, natija hijrat tha.`
- gold:  `woh log jin ke mufadaat purane nazaam se waabista thay tashaddud par atar aaye, nateeja hijrat tha.`
- rules: `woh log jin ke mufadaat puraane nazaam se wabasta the tashaddud par utar aaye, natija hijrat tha.`
- hybrid: `woh log jin ke mafidaat poran nazaam se wabastaa the tashaddud par ataar aaye, naatiya hijrat tha.`

**dk-001144** +6 char edits
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- rules: `muraqqid par darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- hybrid: `muraqee ad par darbar 1330 mein tameer kiya gaya jo murabba numaa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaash kaar mazeyan kaam kiya gaya hai.`

**dk-001679** +6 char edits
- noisy: `zamana qadeem aur qaroone wusta ke ahad mein bhi dumdaar saiyaron ka inderaaj cheeni taqaweem mein musalsal hota raha hai jis ke baaqaaida suboot ab cheeni falkiyaat kee taareekh mein milte hain.`
- gold:  `zamana qadeem aur qarun wusta ke ahad mein bhi dumdaar sayyaron ka inderaaj cheeni taqaweem mein musalsal hota raha hai jis ke baqaida saboot ab cheeni falkiyaat ki tareekh mein milte hain.`
- rules: `zamana qadeem aur qaroone wusta ke ahad mein bhi dumdaar saiyaron ka inderaaj cheeni taqaweem mein musalsal hota raha hai jis ke baaqaaida suboot ab cheeni falkiyaat ki taareekh mein milte hain.`
- hybrid: `zamana qadeem aur qaroone wusta ke ahaad mein bhi dumdaar sayyaron ka inderaaj cheeni taaqeem mein musalsal hota raha hai jis ke baqaaida soobit ab cheeni falkeeyaat ki tareekh mein milte hain.`
