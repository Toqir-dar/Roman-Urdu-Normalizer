# Errors: test_real / llm

- rows: 394 · CER 0.0667 · WER 0.1712
- rows with any word error: 318
- share of all char edits from the worst 10 rows: **13.3%**; from the worst 10% (39 rows): **36.3%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 1 | 1.4% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 253 | 252 | 0 | 0 | 1 |
| over_corrected | 426 | 423 | 1 | 2 | 0 |
| wrong_fix | 323 | 323 | 0 | 0 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 3× `ki` → gold `ke` / pred `ki`
- 3× `star` → gold `stor` / pred `star`
- 3× `hani` → gold `haani` / pred `hani`
- 2× `ek` → gold `aik` / pred `ek`
- 2× `zat` → gold `zaat` / pred `zat`
- 2× `kyunkay` → gold `kyunke` / pred `kyunkay`
- 2× `sahaara` → gold `sahara` / pred `sahaara`
- 2× `foton` → gold `photon` / pred `foton`
- 1× `suraj` → gold `sooraj` / pred `suraj`
- 1× `paise` → gold `pesh` / pred `paise`
- 1× `faujion` → gold `faujiyon` / pred `faujion`
- 1× `shauq` → gold `shoq` / pred `shauq`
- 1× `das` → gold `daas` / pred `das`
- 1× `par` → gold `paar` / pred `par`
- 1× `wale` → gold `waale` / pred `wale`
- 1× `farwari` → gold `february` / pred `farwari`
- 1× `haleem` → gold `alhalim` / pred `haleem`
- 1× `aakhiri` → gold `aakhri` / pred `aakhiri`
- 1× `depot` → gold `depo` / pred `depot`
- 1× `paal` → gold `pal` / pred `paal`
- 1× `kaafi` → gold `kaafi fee` / pred `kaafi`
- 1× `janaab` → gold `janab` / pred `janaab`
- 1× `kamaai` → gold `kamai` / pred `kamaai`
- 1× `kuda` → gold `khuda` / pred `kuda`
- 1× `bhaarti` → gold `bharti` / pred `bhaarti`

### Top over_corrected (noisy → gold / pred)

- 3× `unhein` → gold `unhein` / pred `unhain`
- 2× `maqbool` → gold `maqbool` / pred `mukammal`
- 2× `muashi` → gold `muashi` / pred `maashi`
- 2× `guzar` → gold `guzar` / pred `guzaar`
- 2× `jauhar` → gold `jauhar` / pred `johar`
- 2× `sire` → gold `sire` / pred `sira`
- 2× `main` → gold `main` / pred `mein`
- 2× `toranto` → gold `toranto` / pred `toronto`
- 2× `bi` → gold `bi` / pred `bhi`
- 2× `maaloomaat` → gold `maaloomaat` / pred `maloomaat`
- 2× `chaandi` → gold `chaandi` / pred `chandhi`
- 2× `gend` → gold `gend` / pred `gand`
- 2× `web` → gold `web` / pred `wein`
- 2× `theek` → gold `theek` / pred `tehreek`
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
- 2× `maloom` → gold `maloom` / pred `maaloom`

### Top wrong_fix (noisy → gold / pred)

- 3× `falaahi` → gold `falahi` / pred `falamid`
- 2× `irtekaab` → gold `irtakaab` / pred `artekab`
- 2× `tahwaar` → gold `tehwar` / pred `tahwar`
- 2× `maana` → gold `maani` / pred `maanah`
- 2× `sehne` → gold `sahan` / pred `sehna`
- 2× `sultunate` → gold `saltanat` / pred `sultanat`
- 2× `unnis` → gold `anees` / pred `unis`
- 2× `ektis` → gold `ikattis` / pred `ekats`
- 2× `hamara` → gold `humara` / pred `hamaara`
- 2× `darjae` → gold `darja` / pred `darrjaret`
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
- 1× `guzishta` → gold `guzashta` / pred `guzashtah`
- 1× `shshm` → gold `shashum` / pred `shaam`
- 1× `pop` → gold `pope` / pred `papan`
- 1× `fil faro` → gold `alfaroo` / pred `fil faroo`
- 1× `supurde` → gold `supurd` / pred `supurdah`

## Worst 25 rows (by char edits)

**dk-002712** char_edits=38 CER=0.0909 WER=0.1944 tags=-
- noisy: `inhen do hazaar teen mein Balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talluq kakur qabeeley se hai aur un ke abao ajdaad Balochistan ke zila sob se hijrat karkay Peshawar aeye they lehaza taenati ke waqt balouch aur pshtonon ke mumkina aitraaz ko rafa karne ke liye sarkari taur par inhen Balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`
- gold:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur choonki un ka taalluq kakar qabile se hai aur un ke aabao ajdaad balochistan ke zila zob se hijrat karke peshawar aaye thay lihaaza tahaiynatee ke waqt baloch aur pashtunon ke mumkina aetaras ko rafaa karne ke liye sarkari taur par inhein balochistan ka maqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaai gayi.`
- pred:  `inhein do hazaar teen mein balochistan ka governor muqarrar kiya gaya tha aur chunkay un ka talaaq karkun qaabiliyay se hai aur un ke abao ajdaad balochistan ke zila soob se hijrat karke peshawar aaye thay lehaza taenati ke waqt baluch aur pshtonon ke mamkinah aitaraaz ko rafaa karne ke liye sarkari taur par inhein balochistan ka muqami saabit karne ke liye media par sarkari taur par baqaida aik muhim chalaye gayi.`

**dk-001975** char_edits=33 CER=0.0766 WER=0.2899 tags=-
- noisy: `Minhaj Welfare Foundation, tahreek Minhajul Quran ka falaahi idaarah hai, jis kee buniyaad 17 October 1989 mein rakhi gayi. Ye falaahi idaarah qudrati aafaat mein hangaami imdaadi sargarmiyon mein hissa lene ke alaawah mustaqil naueeyat ke falaahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon kee taaleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahaara jodon kee ijtemayi shadiyaan waghairah shaamil hain.`
- gold:  `minhaaj welfare foundation, tehreek minhaaj alquran ka falahi idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falahi idaarah qudrati aafaat mein hungami imdaadi sargarmiyon mein hissa lene ke alawa mustaqil nauyiat ke falahi mansooba jaat par bhi kaam karta hai, jin mein yateem aur be sahara bachchon ki taleem aur kafaalat ka mansooba aaghosh ghareeb wa be sahara jodon ki ijtemayee shadian waghaira shaamil hain.`
- pred:  `minhaj welfare foundation, tehreek minhajul quran ka falamid idaarah hai, jis ki bunyad 17 october 1989 mein rakhi gayi. yeh falamid idaarah qudrati aafat mein hangaami imdai adari sargarmiyon mein hissa lane ke alawa mustaqil naueeyat ke falamid mansoobah jaat par bhi kaam karta hai, jin mein yateem aur be sahaara bachchon ki taleem aur kafaalat ka mansoob aaghoosh gharib wa be sahaara jodon ki ijtemayi shadiyan waghaira shaamil hain.`

**dk-002398** char_edits=31 CER=0.1255 WER=0.2 tags=['dropped_words']
- noisy: `to wo arz karne lage tama ke mutaalliq arz ye hai ki ba-Khuda aap ke qabze mein koi maal nahin) jis ka koi laalach kare)aur khauf ke mutaalliq guzaarish hai ki ba-Khuda main aise shahar mein rahta hoon jahaan aap ke lashkar nahin pahunch sakte.`
- gold:  `to woh arz karne lage tamah ke mutaalliq arz yeh hai ke - ba khuda aap ke qabze mein koi maal nahi) jis ka koi lalach kare) aur khauf ke mutaalliq guzarish hai ke - ba khuda mein aise shahar mein rahta hoon jahan aap ke lashkar nahi pahunch sakte.`
- pred:  `to woh arz karne lage tama ke mutaalliq arz yeh hai ke - ba khuda aap ke qabze mein koi mal (nahi) aur khauf ke mutaalliq guzaarish hai ke - ba khuda mein aise shahar mein rahaat hoon jahan aap ke lashkar nahi pahunch sakte.`

**dk-002918** char_edits=31 CER=0.0963 WER=0.2295 tags=-
- noisy: `jab khitti simt dugni ho jati hai, to tawanai ki kasafat aath gina se kam hoti hai; asheaie tawanai ki kasafat is se bhi ziyada is waqt kam hoti hai jab kaayenaat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateejay mein foton ke muntashir honay ke ilawa hota hai.`
- gold:  `jab khatee simt dugni ho jati hai, to tawanai ki kasafat aath guna se kam hoti hai; ahsayayi tawanai ki kasafat is se bhi zyada is waqt kam hoti hai jab kainat phailti hai kyunke har photon ka tole mauj khainchta (surkh mantaqli ki taraf ho jata) hai, yeh phelao ke nateeje mein photon ke muntashar hone ke alawa hota hai.`
- pred:  `jab khitte simt dugni ho jati hai, to tawanai ki kasfatt aath ginah se kam hoti hai; ashae tawanai ki kasfatt is se bhi zyada is waqt kam hoti hai jab kayenat phelti hai kyunkay har foton ka tole mouj khinchtaa (surkh muntaqili ki taraf ho jata) hai, yeh phelao ke nateeje mein foton ke muntasheer hone ke alawa hota hai.`

**dk-000154** char_edits=29 CER=0.179 WER=0.2333 tags=-
- noisy: `school jane ke liye aksar darya ter kar par karne wale parnab ne zamin se uth kar kai maqam hasil kiye aur aaj bilaakhir mulk ke supreme shehri ban gaye.`
- gold:  `school jaane ke liye aksar dariya teer kar paar karne waale parnab ne zameen se uth kar kayi muqaam haasil kiye aur aaj bilaakhir mulk ke supreme shehri bin gaye.`
- pred:  `school jaane ke liye aksar dariya tar qarib par qaraar wale parnab ne zameen se uth kar kayi muqaam haasil kiye aur aaj bilakir mulk ke supreme shahrein bin gaye.`

**dk-001443** char_edits=28 CER=0.1366 WER=0.3514 tags=-
- noisy: `hukoomati mahakmon mein Publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bada hissa hazam kar jaate hain.`
- gold:  `hukumati mahkamo mein public ke tax ka paisa jo mukhtalif taraqiyati, falahi aur islaahi kamon ke liye mukhtas hota hai is ke zimmedaaraan khirad burd kar ke is fund ka aik bara hissa hazam kar jaate hain.`
- pred:  `hukumati mahakmon mein publich ke taqseem ka paise jo mukhtalif taraqqiati, falihi aur islaahi kaamon ke liye makhtas hota hai is ke zamindar ane khurd burd kar ke is fund ka aik bara hissa haazam kar jaye hain.`

**dk-003586** char_edits=28 CER=0.0933 WER=0.25 tags=-
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- pred:  `aur afail hasana mein log us ke naqshe qadam par chalte hain isi maanah ki taraf ishaarah karte huye ali ibn abi talib ne farmaya ke alami tha qaim baqat rahen ge agarchaun un ki shakhsiyateen is duniya se faana ho jati hain lekin un ke aasaar logon ke dilon par baqi rahte hain haabri ki jama ahbar aati hai.`

**dk-000658** char_edits=27 CER=0.0539 WER=0.129 tags=-
- noisy: `band road ke rihaishi Habib Ullah aur Mohammad Akram ne bataya ke hamare ghar ke qareeb raat hote hi Plastic jalna shuroo ho jaata hai jis se saans lena bhi doobhar hota hai jabki ham sab ko khaansi, damma aur jild kee beemariyan laa-haq hain, unhon ne bataya ki is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain ham ne mutaddid baar mutalliqa idaaron ko darkhwastein deen ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- gold:  `band road ke rihaishi habib allah aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalna shuroo ho jata hai jis se saans lena bhi dobhar hota hai jabke hum sab ko khansi, dama aur jild ki beemariyan - la haq hain, unho ne bataya ke is ilaaqe mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gaisein nikalti hain hum ne mutadid baar mutaliqa idaaron ko darkhwasten den ke aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`
- pred:  `band road ke rihaishi habib ala huwa aur mohammad akram ne bataya ke hamaare ghar ke qareeb raat hote hi plastic jalaanah shuroo ho jata hai jis se saans lena bhi doobhaar hota hai jabke hum sab ko khasani, damma aur jild ki beemariyan - la haq hain, unhon ne bataya ke is ilaqa mein deegar aise kaarkhane bhi hain jin se deegar badboo daar gas nikalti hain hum ne mutadid baar mutalliqa idaaron ko darkhwastatein den ki aabaadi se in kaarkhanon ko muntaqil kiya jaye magar hamari darkhwast par koi amal na hua.`

**dk-003177** char_edits=27 CER=0.18 WER=0.3077 tags=-
- noisy: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata he jabke satah par darjae hararat andazan 5000 degree centi grade rehta he.`
- gold:  `badalon ke balayi sire par darja hararat manfi 218 degree tak pahunch jata hai jabke satah par darja hararat andaza 5000 degree centi grade rahta hai.`
- pred:  `badalon ke balai sir par darrjaret haarmeef 218 degree tak pahunch jata hai jabke satah par darrjaret haarmeef 5000 degree centi grade rahta hai.`

**dk-001325** char_edits=26 CER=0.082 WER=0.1667 tags=-
- noisy: `web safhaat per talaash wale box aam taur per saarfeen ko web talaash ke engine server side script mein jama karne ke liye ek sawaal mein dakhil karne ki ijazat di jaati hai, jahan ek index ka data base in inderaajaat ke liye darj kiya jata hai jis mein ek ya ziyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- gold:  `web safhaat par talaash waale books aam taur par saarfeen ko web talaash ke engine server side screept mein jama karne ke liye aik sawal mein daakhil karne ki ijazat di jati hai, jahan aik index ka ddaita bees in andrajat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlooba alfaaz ki tehqeeq hoti hai.`
- pred:  `wein safhaat par talaash waale box aam taur par sarfain ko wein talaash ke engine server side script mein jama karne ke liye aik sawal mein dakhil karne ki ijazat di jati hai, jahan aik index ka data base in inderaajaat ke liye darj kiya jata hai jis mein aik ya zyada saarif ke matlab alfaaz ki tehqeeq hoti hai.`

**dk-000114** char_edits=23 CER=0.1437 WER=0.3214 tags=-
- noisy: `ilaawah azeen chari sadkon kee taameer, jang ke dauraan khemon kee tanseeb, khaane kee taiyaari aur faujion ko tibbi imdaad kee farahmi ke farayiz bhi anjaam deti thee.`
- gold:  `alawa azeen chari sadkon ki taameer, jung ke dauraan khemon ki tanseeb, khaane ki tayari aur faujiyon ko tibbi imdaad ki faraahmi ke faraiz bhi anjaam deti thi.`
- pred:  `ilaaawah aazeen chaarai sadkon ki tamaam, jung ke dauraan khonon ki tanseeb, khaane ki teyaeeri aur faujion ko tibbi amaadid ki farahmi ke faraiz bhi anjaam deti thi.`

**dk-002305** char_edits=23 CER=0.1031 WER=0.2683 tags=-
- noisy: `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke pur-aman muzaahiron aur be gunaah zaayereen par laathiyaan barsayee gayin, hawaala zindaan kiya gaya aur un kee bahut see ibaadat gaahon par hamle bhi kiye gaye.`
- gold:  `65 is dauraan mein sikhon ko kadi aazmaaishon se guzarna pada, un ke - par aman muzahiron aur be gunaah zaerin par laathiyaan barsayee gayin, hawala zindaan kiya gaya aur un ki bohat si ibadat gahon par hamle bhi kiye gaye.`
- pred:  `65 is dauraan mein sikhon ko kadi azmaaishon se guzarana pada, un ke - pur aman muzaahiron aur be gunaah zaaireen par laathiyan barsiyaa geen, hawala zindan kiya gaya aur un ki bohat se ibadat gahon par hamla bhi kiye gaye.`

**dk-001144** char_edits=22 CER=0.1202 WER=0.2857 tags=-
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- pred:  `muraqee ad par darbar 1330 mein taleem kiya gaya jo marbaha numaa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaash kaar mazeyan kaam kiya gaya hai.`

**dk-000621** char_edits=21 CER=0.2442 WER=0.4286 tags=-
- noisy: `bhagodia tahwaar ya bhagodia raqs ka tahwaar madhya pradesh ka aik qabayeli tahwaar hai.`
- gold:  `bhagodia tehwar ya bhagodia raqs ka tehwar madhya pradesh ka aik khabayili tehwar hai.`
- pred:  `bhagodia tahwar ya bhagodia raqs ka tahwar madhy pradesh ka aik qabile lihaziyat tahwaar hai.`

**dk-000801** char_edits=21 CER=0.0612 WER=0.127 tags=-
- noisy: `1928 mein jab turkey ko aik secular riyasat qarar diya gaya to laa-deeni nizaam ke haami anasir ney tarane par sakht aatrazat kiye aur is ko badalna chaha kyunkay is mein islami jazbaat numaya they lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab nah ho saki aur yun istiqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- gold:  `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aitarazat kiye aur is ko badalna chahaa kyunke is mein islami jazbaat numaya thay lekin is tarane ki ghair mamooli maqboliat ke baais yeh koshish kamyaab na ho saki aur yun astaqlal marshi aaj bhi turkey ka qaumi taranah hai.`
- pred:  `1928 mein jab turkey ko aik secular riyasat qaraar diya gaya to - la deeni nazaam ke haami anasir ne tarane par sakht aatarzat kiye aur is ko badalna chahein kyunkay is mein islami jazbaat numaya thay lekin is tarane ki ghair mamul maqboliat ke bas yeh koshish kamyaab na ho saki aur yun istilaal marasi aaj bhi turkey ka qaumi tareenah hai.`

**dk-002881** char_edits=21 CER=0.1892 WER=0.1667 tags=-
- noisy: `doosri taraf Mahmood Ghaznavi ke do hamlon mein Multan se sihon tak phaily qaraamta hukoomat khatam ho gayi.`
- gold:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se sehwan tak phaili khiramathah hukumat khatam ho gayi.`
- pred:  `doosri taraf mahmood ghaznavi ke do hamlon mein multan se shahin tak pahle qaramta hukumat khatam ho gayi.`

**dk-003149** char_edits=21 CER=0.101 WER=0.1842 tags=-
- noisy: `sadr rother ford ne is qanun ko veto kar diya laiking is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanun tashkil de diya gaya.`
- gold:  `sadar radr ford ne is qanoon ko veto kar diya lekin is ke baad cheeni tarikeene watan ki aamad par pabandiyan lagane ke liye berlingen muahide (jonsta nism tha) ki jagah aik naya qanoon tashkeel de diya gaya.`
- pred:  `sadar rother ford ne is qanoon ko waqt kar diya layaking is ke baad cheeni tareen watan ki aamad par pabandiyan lageni ke liye berlingu muahide (junta nism tha) ki jagah aik naya qanoon tashkeel de diya gaya.`

**dk-001667** char_edits=20 CER=0.0545 WER=0.1528 tags=-
- noisy: `aur agar yeh soorat-e haal aisi hi rahi to aindah das saloon ke baad tamam khitta alouda ho jaye ga aur qoum kahr fard kisi nah kisi bemari mein mubtala ho jaye ga aur aik aisa ghambeer masla bin jaye ga ke jis ki rokkk thaam bahut mushkil ho jaye gi magar mutaliqa sarkari idaray qawaneen honay ke bawajood is ki bandish ke liye kayi munasib iqdamaat nah kar sakay.`
- gold:  `aur agar yeh soorat - e haal aisi hi rahi to aindah das saloon ke baad tamaam khitta aaloodah ho jaye ga aur qaum kahir fard kisi na kisi beemari mein mubtala ho jaye ga aur aik aisa ghambeer maslah bin jaye ga ke jis ki rok thaam bohat mushkil ho jaye gi magar mutaliqa sarkari idare qawanin hone ke bawajood is ki bandish ke liye kayi munasib iqdaamaat na kar sake.`
- pred:  `aur agar yeh soorat - - e haal aisi hi rahi to indah das saloon ke baad tamaam khitta alouda ho jaye ga aur qaum khar fair kisi na kisi beemari mein mubtala ho jaye ga aur aik aisa ghambeer masla bin jaye ga ke jis ki rookthaam bohat mushkil ho jaye gi magar mutaalliq sarkari idare qawanin hone ke bawajood is ki bandish ke liye kayi munasib iqdaamat nahi kar sake.`

**dk-000791** char_edits=19 CER=0.0888 WER=0.2 tags=-
- noisy: `us pak zat ki qasam jis ke qabze main meri jan he agar main us ko dekh lun to us waqt tak us se juda na hun ga jab tak ke wo mar na jaye ya main shaheed na ho jaun" ittifaq se abujahal ka guzar samne se hua.`
- gold:  `us pak zaat ki qism jis ke qabze mein meri jaan hai agar mein us ko dekh lon to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya mein shaheed na ho jaon " ittefaaq se abujahal ka guzar saamne se hua.`
- pred:  `us pak zat ki qaasm jis ke qabz mein meri jaan hai agar mein us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shahid na ho jaun " atifqa se abujahal ka guzaar samne se hua.`

**dk-001314** char_edits=19 CER=0.1681 WER=0.3333 tags=-
- noisy: `un ki bivi, parneet kor rukne parliman aur san 2009AD se 2014AD tak wazeere mamlakat baraye umoore kharja raheen.`
- gold:  `un ki biwi, parneet core rukn parliman aur 2009 san ad se 2014 ad tak wazeer mumlikat baraye umoor kharja raheen.`
- pred:  `un ki biwi, parineet kor ruknay parliman aur san 2009 ad se 2014 ad tak wazeer mamlakaat baraye amoomar kharja raheen.`

**dk-001352** char_edits=19 CER=0.0699 WER=0.1455 tags=-
- noisy: `is soorat ka mauzoo insaan ko duniya mein us kee haqeeqee haisiyat se aagaah karna aur ye batana hai ki agar wo apni is haisiyat ko theek theek samajh kar shukr ka rawaiya ikhteyaar kare to is ka anjaam kya hoga aur kufr kee raah chale to kis anjaam se wo do-chaar hoga.`
- gold:  `is surat ka mauzoo insaan ko duniya mein us ki haqeeqi haisiyat se aagaah karna aur yeh batana hai ke agar woh apni is haisiyat ko theek theek samajh kar shukar ka rawaiya ikhtiyar kare to is ka anjaam kiya hoga aur kufr ki raah chale to kis anjaam se woh - do chaar hoga.`
- pred:  `is soorat ka mauzoo insaan ko duniya mein us ki haqeeqi haisiyat se aagha karna aur yeh batana hai ke agar woh apni is haisiyat ko tehreek tehreek samajh kar shukr ka rawaiya ikhtiyar kare to is ka anjaam kya hoga aur kufr ki raah chale to kis anjaam se woh - 2 hoga.`

**dk-002089** char_edits=19 CER=0.1319 WER=0.2308 tags=-
- noisy: `sehne khas ke anduruni janib bhi sange marmar lagaya gaya he jabke sehne khas main chote qaleen numa musalla farsh ke andar hi banaye gaye hen.`
- gold:  `sahan khas ke andruni janib bhi sang marmar lagaya gaya hai jabke sahan khas mein chhote qaleen numa musalla farsh ke andar hi banaye gaye hain.`
- pred:  `sehna khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehna khas mein chota qaleen numa masla farsh ke andar hi banaye gaye hain.`

**dk-001125** char_edits=18 CER=0.0636 WER=0.1579 tags=-
- noisy: `jo tarikhi tafsilaat uper darj ki gai hen un ko nigah main rakh kar sure feel par ghor kiya jaye to ye baat achchi tarah samajh main aa jati he ke is surat main is qadr ikhtisar ke saath sirf ashabul feel par allah taala ke azab ka zikr kar dene par kyun iktifa kiya gaya he.`
- gold:  `jo taareekhi tafsilat oopar darj ki gayi hain un ko nigaah mein rakh kar sure fail par ghor kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is surat mein is qadar akhtasaar ke sath sirf ashaab alfeel par allah taala ke azab ka zikr kar dene par kyun iktefa kiya gaya hai.`
- pred:  `jo tarikh tafsilat upar darj ki gayi hain un ko nigaah mein rakh kar sure feel par ghar kiya jaye to yeh baat achi tarah samajh mein aa jati hai ke is soorat mein is qadar ikhtisaar ke sath sirf ashaal feel par allah taala ke azab ka zikr kar dene par kyun ektifa kiya gaya hai.`

**dk-002088** char_edits=18 CER=0.1011 WER=0.1622 tags=-
- noisy: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jany laga jo 25 November 1845 se 31 May 1930 tak baqaidagi se wusool kiya gaya.`
- gold:  `pul ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baaqaidgy se wasool kiya gaya.`
- pred:  `peel ke aftehaat ke baad teen roz tak is par se guzaar maut tha lekin is ke baad mahsol wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baqaidaagi se wasool kiya gaya.`

**dk-002860** char_edits=18 CER=0.0692 WER=0.3 tags=-
- noisy: `is terah muslim bin Aqeel ko girftaar karne ke liye Abdul Allah bin Ziyad ki sipahh ney Hani ke ghar par chhapa mara magar muslim bin Aqeel ko na paske aur Hani ko girftar karkay lejane ke baad naam nihaad adalati karwai ke baad hani ko qatal kar diya gaya.`
- gold:  `is tarah muslim bin aqeel ko giraftaar karne ke liye abdul allah bin ziyad ki sipah ne haani ke ghar par chhapa maara magar muslim bin aqeel ko na paske aur haani ko giraftaar karke lejane ke baad naam nihaad adalati karwai ke baad haani ko qatl kar diya gaya.`
- pred:  `is tarah muslim bin aqil ko girftaar karne ke liye abdul allah bin ziyad ki sipahi ne hani ke ghar par chhap maara magar muslim bin aqil ko na paske aur hani ko girftaar kar ke lajane ke baad naam nihad adaliyat karwayi ke baad hani ko qatl kar diya gaya.`

## vs rules: 130 rows better, 181 rows worse, 83 equal

### Largest regressions vs rules (top 25)

**dk-003177** +22 char edits
- noisy: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata he jabke satah par darjae hararat andazan 5000 degree centi grade rehta he.`
- gold:  `badalon ke balayi sire par darja hararat manfi 218 degree tak pahunch jata hai jabke satah par darja hararat andaza 5000 degree centi grade rahta hai.`
- rules: `badalon ke balai sire par darjae hararat manfi 218 degree tak pahunch jata hai jabke satah par darjae hararat andazan 5000 degree centi grade rehta hai.`
- llm: `badalon ke balai sir par darrjaret haarmeef 218 degree tak pahunch jata hai jabke satah par darrjaret haarmeef 5000 degree centi grade rahta hai.`

**dk-002398** +18 char edits
- noisy: `to wo arz karne lage tama ke mutaalliq arz ye hai ki ba-Khuda aap ke qabze mein koi maal nahin) jis ka koi laalach kare)aur khauf ke mutaalliq guzaarish hai ki ba-Khuda main aise shahar mein rahta hoon jahaan aap ke lashkar nahin pahunch sakte.`
- gold:  `to woh arz karne lage tamah ke mutaalliq arz yeh hai ke - ba khuda aap ke qabze mein koi maal nahi) jis ka koi lalach kare) aur khauf ke mutaalliq guzarish hai ke - ba khuda mein aise shahar mein rahta hoon jahan aap ke lashkar nahi pahunch sakte.`
- rules: `to woh arz karne lage tama ke mutaalliq arz yeh hai ki ba-khuda aap ke qabze mein koi maal nahi) jis ka koi laalach kare)aur khauf ke mutaalliq guzaarish hai ki ba-khuda mein aise shahar mein rahta hoon jahaan aap ke lashkar nahi pahunch sakte.`
- llm: `to woh arz karne lage tama ke mutaalliq arz yeh hai ke - ba khuda aap ke qabze mein koi mal (nahi) aur khauf ke mutaalliq guzaarish hai ke - ba khuda mein aise shahar mein rahaat hoon jahan aap ke lashkar nahi pahunch sakte.`

**dk-000154** +17 char edits
- noisy: `school jane ke liye aksar darya ter kar par karne wale parnab ne zamin se uth kar kai maqam hasil kiye aur aaj bilaakhir mulk ke supreme shehri ban gaye.`
- gold:  `school jaane ke liye aksar dariya teer kar paar karne waale parnab ne zameen se uth kar kayi muqaam haasil kiye aur aaj bilaakhir mulk ke supreme shehri bin gaye.`
- rules: `school jane ke liye aksar darya ter kar par karne wale parnab ne zamin se uth kar kai maqam hasil kiye aur aaj bilaakhir mulk ke supreme shehri ban gaye.`
- llm: `school jaane ke liye aksar dariya tar qarib par qaraar wale parnab ne zameen se uth kar kayi muqaam haasil kiye aur aaj bilakir mulk ke supreme shahrein bin gaye.`

**dk-003060** +14 char edits
- noisy: `intefazae shobania naakaam hui to wo Iraq se nikal kar London hijrat kar gaye aur bhai Syed Mohammad Taqi kee wafaat ke baad Ayatullah Khoi Foundation ke sarbaraah bane.`
- gold:  `intefazae shobania nakam hui to woh iraq se nikal kar london hijrat kar gaye aur bhai syed mohammad taqi ki wafaat ke baad ayatullah khoi foundation ke sarbarah bane.`
- rules: `intefazae shobania naakaam hui to woh iraq se nikal kar london hijrat kar gaye aur bhai syed mohammad taqi ki wafaat ke baad ayatullah khoi foundation ke sarbaraah bane.`
- llm: `intifaz shobeen nakaam hui to woh iraq se nikal kar london hijrat kar gaye aur bhai syed mohammad taqee qadeem ki wafaat ke baad ayatullah khoi foundation ke sarbarah bane.`

**dk-003089** +14 char edits
- noisy: `agar hum is tariqa se taash ke patton ko tarteeb lagana chaahte hain to pehle ye maloom karein ge ke woh pehle hi tarteeb mein hain ya nahin.`
- gold:  `agar hum is tareeqa se taash ke patto ko tarteeb lagana chahte hain to pehle yeh maloom karein ge ke woh pehle hi tarteeb mein hain ya nahi.`
- rules: `agar hum is tariqa se taash ke patton ko tarteeb lagana chaahte hain to pehle yeh maloom karein ge ke woh pehle hi tarteeb mein hain ya nahi.`
- llm: `agar hum is tareeqa se taash ke patton ko tarbiyat lagana chahtay hain to pehle yeh maaloom karein ge ke woh pehle hi tarbiyat mein hain ya nahi.`

**dk-001443** +13 char edits
- noisy: `hukoomati mahakmon mein Publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bada hissa hazam kar jaate hain.`
- gold:  `hukumati mahkamo mein public ke tax ka paisa jo mukhtalif taraqiyati, falahi aur islaahi kamon ke liye mukhtas hota hai is ke zimmedaaraan khirad burd kar ke is fund ka aik bara hissa hazam kar jaate hain.`
- rules: `hukoomati mahakmon mein publich ke tax ka paisa jo mukhtalif taraqqiyaati, falaahi aur islaahi kaamon ke liye makhtas hota hai is ke zimmedaaraan khurd burd kar ke is fund ka ek bara hissa hazam kar jaate hain.`
- llm: `hukumati mahakmon mein publich ke taqseem ka paise jo mukhtalif taraqqiati, falihi aur islaahi kaamon ke liye makhtas hota hai is ke zamindar ane khurd burd kar ke is fund ka aik bara hissa haazam kar jaye hain.`

**dk-000621** +12 char edits
- noisy: `bhagodia tahwaar ya bhagodia raqs ka tahwaar madhya pradesh ka aik qabayeli tahwaar hai.`
- gold:  `bhagodia tehwar ya bhagodia raqs ka tehwar madhya pradesh ka aik khabayili tehwar hai.`
- rules: `bhagodia tahwaar ya bhagodia raqs ka tahwaar madhya pradesh ka aik qabayeli tahwaar hai.`
- llm: `bhagodia tahwar ya bhagodia raqs ka tahwar madhy pradesh ka aik qabile lihaziyat tahwaar hai.`

**dk-001144** +12 char edits
- noisy: `muraqqid per darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis per sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- gold:  `marqad par darbaar 1330 mein taameer kiya gaya jo murabba numa hai aur is ki bulandi 30 foot hai, wast mein aik buland gumbad hai jis par sabz kaashi kaar muzayyan kaam kiya gaya hai.`
- rules: `muraqqid par darbaar 1330 mein tameer kiya gaya jo murabba numa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaashi kaar mazayyan kaam kiya gaya hai.`
- llm: `muraqee ad par darbar 1330 mein taleem kiya gaya jo marbaha numaa hai aur is ki bulandi 30 fit hai, wast mein aik buland gunbad hai jis par sabz kaash kaar mazeyan kaam kiya gaya hai.`

**dk-001266** +12 char edits
- noisy: `maslan wo aapke market se sona, chaandi, gundam, waghairah, gharz har cheez khareed sakte hain.`
- gold:  `maslan woh aapkay market se sona, chaandi, gundum, waghaira, gharaz har cheez khareed sakte hain.`
- rules: `maslan woh aapke market se sona, chaandi, gundam, waghairah, gharz har cheez khareed sakte hain.`
- llm: `maslan woh aapke markaz se sona, chandhi, gundam, vajirat, ghara zar har cheez kharid sakte hain.`

**dk-003586** +12 char edits
- noisy: `aur afaale hasana main log us ke naqshe qadam par chalte hen isi maana ki taraf ishara karte huye Ali ibne abi talib ne farmaya ke ulama ta qayamat baqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain laikin un ke aasar logon ke dilon par baqi rehte hen hibr ki jama ahbar aati he.`
- gold:  `aur afaal hasanah mein log us ke naqsh qadam par chalte hain isi maani ki taraf ishara karte huye ali ibn abi talib ne farmaya ke ulema ta qayamat baqi raheen ge agarcha un ki shakhsiatin is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baqi rahte hain hibr ki jama ahbar aati hai.`
- rules: `aur afaale hasana mein log us ke naqshe qadam par chalte hain isi maana ki taraf ishara karte hue ali ibne abhi talib ne farmaya ke ulama tha qayamat baaqi rahen ge agarche un ki shakhsiyaten is duniya se fana ho jati hain lekin un ke aasar logon ke dilon par baaqi rehte hain hibr ki jama ahbar aati hai.`
- llm: `aur afail hasana mein log us ke naqshe qadam par chalte hain isi maanah ki taraf ishaarah karte huye ali ibn abi talib ne farmaya ke alami tha qaim baqat rahen ge agarchaun un ki shakhsiyateen is duniya se faana ho jati hain lekin un ke aasaar logon ke dilon par baqi rahte hain haabri ki jama ahbar aati hai.`

**dk-000114** +11 char edits
- noisy: `ilaawah azeen chari sadkon kee taameer, jang ke dauraan khemon kee tanseeb, khaane kee taiyaari aur faujion ko tibbi imdaad kee farahmi ke farayiz bhi anjaam deti thee.`
- gold:  `alawa azeen chari sadkon ki taameer, jung ke dauraan khemon ki tanseeb, khaane ki tayari aur faujiyon ko tibbi imdaad ki faraahmi ke faraiz bhi anjaam deti thi.`
- rules: `ilaawah azeen chari sadkon ki taameer, jang ke dauraan khemon ki tanseeb, khaane ki taiyaari aur faujion ko tibbi imdaad ki farahmi ke farayiz bhi anjaam deti thee.`
- llm: `ilaaawah aazeen chaarai sadkon ki tamaam, jung ke dauraan khonon ki tanseeb, khaane ki teyaeeri aur faujion ko tibbi amaadid ki farahmi ke faraiz bhi anjaam deti thi.`

**dk-002088** +11 char edits
- noisy: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jany laga jo 25 November 1845 se 31 May 1930 tak baqaidagi se wusool kiya gaya.`
- gold:  `pul ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baaqaidgy se wasool kiya gaya.`
- rules: `pel ke iftitah ke baad teen roz tak is par se guzar muft tha lekin is ke baad mehsool wusool kiya jane laga jo 25 november 1845 se 31 may 1930 tak baqaidagi se wusool kiya gaya.`
- llm: `peel ke aftehaat ke baad teen roz tak is par se guzaar maut tha lekin is ke baad mahsol wasool kiya jaane laga jo 25 november 1845 se 31 may 1930 tak baqaidaagi se wasool kiya gaya.`

**dk-002120** +11 char edits
- noisy: `jarwislew heroski aik check kemiadan aur mujid the un ka shoba peelurelugraphi tha.`
- gold:  `jarwislew heroski aik check kemiadan aur mujid thay un ka shoba peelurelugraphi tha.`
- rules: `jarwislew heroski aik check kemiadan aur mujid the un ka shoba peelurelugraphi tha.`
- llm: `jarwislew heroski aik chek kimadadan aur mazayed thayun ka shoba peelerlagraphi tha.`

**dk-000813** +10 char edits
- noisy: `unhon ne 1848 mein babi mazhab qubool karne se 4 saal qabl huqooqe niswaan aur aurat ke mard ke barabar huqooq kee baat kee thi.`
- gold:  `unhon ne 1848 mein babi mazhab qubool karne se 4 saal qabl huqooq niswan aur aurat ke mard ke barabar huqooq ki baat ki thi.`
- rules: `unhon ne 1848 mein babi mazhab qubool karne se 4 saal qabl huqooqe niswaan aur aurat ke mard ke barabar huqooq ki baat ki thi.`
- llm: `unhon ne 1848 mein baba mazhab qubool karne se 4 saal qabl hukoomate niswan aur aarat ke mard ke barabar hukoomaat ki baat ki thi.`

**dk-001631** +10 char edits
- noisy: `Karachi se bazariya stemer ye safar hua tha.`
- gold:  `karachi se bazaria stemer yeh safar hua tha.`
- rules: `karachi se bazariya stemer yeh safar hua tha.`
- llm: `karachi se bazar aamir yeh safar hua tha.`

**dk-002089** +10 char edits
- noisy: `sehne khas ke anduruni janib bhi sange marmar lagaya gaya he jabke sehne khas main chote qaleen numa musalla farsh ke andar hi banaye gaye hen.`
- gold:  `sahan khas ke andruni janib bhi sang marmar lagaya gaya hai jabke sahan khas mein chhote qaleen numa musalla farsh ke andar hi banaye gaye hain.`
- rules: `sehne khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehne khas mein chote qaleen numa musalla farsh ke andar hi banaye gaye hain.`
- llm: `sehna khas ke anduruni janib bhi sange marmar lagaya gaya hai jabke sehna khas mein chota qaleen numa masla farsh ke andar hi banaye gaye hain.`

**dk-002885** +10 char edits
- noisy: `Keni Sogimori kee taraf se tashkeel diya gaya, ye sab se pahle video games pokemon red aur blue aur in kee tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, Spenof unwaanaat aur saath saath harkat pazeeree ke muwaafiqat mein shaya hua.`
- gold:  `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein franchise ke mukhtalif saman, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- rules: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tarteebon mein shaya hua aur baad mein frenchise ke mukhtalif saamaan, spenof unwaanaat aur sath sath harkat pazeeree ke muwaafiqat mein shaya hua.`
- llm: `keni sogimori ki taraf se tashkeel diya gaya, yeh sab se pehle video games pokemon red aur blue aur in ki tartibon mein shaya hua aur baad mein frenchise ke mukhtalif saamna, spenof unwaanaat aur sath sath harkat pazeeray ke maufqat mein shaya hua.`

**dk-003594** +9 char edits
- noisy: `insaani taraqqiyaati ishaaria`
- gold:  `insaani taraqiyati ishariya`
- rules: `insaani taraqqiyaati ishaaria`
- llm: `insaani taraqqi aitaaheer`

**dk-000180** +8 char edits
- noisy: `Abdul Haleem Sharar, guzishta Lucknow - Mashriqi tamaddun ka aakhiri namoona, safha 119, Naseem Book Depot, 1974`
- gold:  `abdul alhalim sharar, guzashta lucknow - mashriqi tamaddun ka aakhri namoona, safha 119, naseem book depo, 1974`
- rules: `abdul haleem sharar, guzashta lucknow - mashriqi tamaddun ka aakhiri namoona, safha 119, naseem book depot, 1974`
- llm: `abdul haleem sharar, guzashtah lucknow - mashriq tamaudan ka aakhiri namaa, safha 119, naseem book depot, 1974`

**dk-000720** +8 char edits
- noisy: `Ab unhein apne Khudawand Khuda se behtar taur par aashna hone kee zaroorat thi.`
- gold:  `ab unhein apne khudawand khuda se behtar taur par aashna hone ke zaroorat thi.`
- rules: `ab unhein apne khudawand khuda se behtar taur par aashna hone ki zaroorat thi.`
- llm: `abunhain apne khudwanda khuda se behtar taur par ashaanah hone ki zaroorat thi.`

**dk-000791** +8 char edits
- noisy: `us pak zat ki qasam jis ke qabze main meri jan he agar main us ko dekh lun to us waqt tak us se juda na hun ga jab tak ke wo mar na jaye ya main shaheed na ho jaun" ittifaq se abujahal ka guzar samne se hua.`
- gold:  `us pak zaat ki qism jis ke qabze mein meri jaan hai agar mein us ko dekh lon to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya mein shaheed na ho jaon " ittefaaq se abujahal ka guzar saamne se hua.`
- rules: `us pak zat ki qasam jis ke qabze mein meri jaan hai agar main us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shaheed na ho jaun" ittifaq se abujahal ka guzar samne se hua.`
- llm: `us pak zat ki qaasm jis ke qabz mein meri jaan hai agar mein us ko dekh lun to us waqt tak us se juda na hoon ga jab tak ke woh mar na jaye ya main shahid na ho jaun " atifqa se abujahal ka guzaar samne se hua.`

**dk-002090** +8 char edits
- noisy: `farsi, arabic aur urdu zabaan se kaafi waaqfiyat paida karli.`
- gold:  `farsi, arabi aur urdu zabaan se kaafi waaqfiyat paida karli.`
- rules: `farsi, arabic aur urdu zabaan se kaafi waaqfiyat paida karli.`
- llm: `farsi, arabi aur urdu zabaan se kaafi waqeyefat paida kareel.`

**dk-003082** +8 char edits
- noisy: `syedna saad kahne lage tum Abu Jahal kee itni taraf daari na karo.`
- gold:  `syedna saad kahne lage tum abbu jahal ki itni taraf daari na karo.`
- rules: `syedna saad kahne lage tum abbu jahal ki itni taraf daari na karo.`
- llm: `syedna saad kahne lagay tum abbu jehlal ki itni taraf daryaan na karo.`

**dk-000699** +7 char edits
- noisy: `shahzada Mustafa sultanat usmania ka zahiri waris aur anatolia mein bahut maqbool tha.`
- gold:  `shahzada mustafa saltanat usmania ka zaahiri waris aur anatolia mein bohat maqbool tha.`
- rules: `shahzada mustafa sultanat usmania ka zahiri waris aur anatolia mein bohat maqbool tha.`
- llm: `shahzada mustafa saltanat usmania ka zehri waris aur anatolia mein bohat mukammal tha.`

**dk-001814** +7 char edits
- noisy: `jo bahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- gold:  `jo baahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- rules: `jo bahar waadi mein muyassar hai aur ghaliban yahin se mitti ki yeh teh jamai gayi hogi.`
- llm: `jo baahar waadi mein mauseer hai aur ghaliban yahan se mitti ki yeh tehjamayi gayi hogi.`
