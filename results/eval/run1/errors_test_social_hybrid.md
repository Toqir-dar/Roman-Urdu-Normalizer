# Errors: test_social / hybrid

- rows: 297 · CER 0.0324 · WER 0.1160
- rows with any word error: 180
- share of all char edits from the worst 10 rows: **17.3%**; from the worst 10% (29 rows): **40.2%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 6 | 6.0% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 191 | 180 | 8 | 3 | 0 |
| over_corrected | 68 | 67 | 0 | 1 | 0 |
| wrong_fix | 97 | 89 | 6 | 2 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `karni` → gold `karne` / pred `karni`
- 5× `kya` → gold `kiya` / pred `kya`
- 3× `liya` → gold `liye` / pred `liya`
- 3× `hai` → gold `hain` / pred `hai`
- 3× `ai` → gold `aayi` / pred `ai`
- 2× `husin` → gold `husn` / pred `husin`
- 2× `gouk` → gold `jouq` / pred `gouk`
- 2× `honi` → gold `hone` / pred `honi`
- 2× `koo` → gold `ko` / pred `koo`
- 2× `li` → gold `le` / pred `li`
- 2× `usi` → gold `use` / pred `usi`
- 2× `sa` → gold `se` / pred `sa`
- 2× `ya` → gold `yeh` / pred `ya`
- 2× `jhum` → gold `jhoom` / pred `jhum`
- 2× `lagte` → gold `lagti` / pred `lagte`
- 2× `kaam` → gold `kam` / pred `kaam`
- 2× `be` → gold `bhi` / pred `be`
- 1× `nawajy` → gold `nawaz` / pred `nawajy`
- 1× `gulaamo` → gold `ghulamo` / pred `gulaamo`
- 1× `gea` → gold `gaya` / pred `gea`
- 1× `labi` → gold `lambi` / pred `labi`
- 1× `kaha` → gold `kahan` / pred `kaha`
- 1× `c` → gold `si` / pred `c`
- 1× `hain` → gold `hai` / pred `hain`
- 1× `nain` → gold `mein` / pred `nain`

### Top over_corrected (noisy → gold / pred)

- 2× `yani` → gold `yani` / pred `yaani`
- 2× `main` → gold `main` / pred `mein`
- 1× `kaccha` → gold `kaccha` / pred `kachha`
- 1× `haraam` → gold `haraam` / pred `harraam`
- 1× `tarqiati` → gold `tarqiati` / pred `tariqati`
- 1× `barae` → gold `barae` / pred `baraii`
- 1× `ahazarey` → gold `ahazarey` / pred `ahzaaray`
- 1× `ghasite` → gold `ghasite` / pred `ghasitay`
- 1× `bagawaton` → gold `bagawaton` / pred `begawaton`
- 1× `jaali` → gold `jaali` / pred `jaldi`
- 1× `karongi` → gold `karongi` / pred `karungi`
- 1× `lagtain` → gold `lagtain` / pred `lagtein`
- 1× `taveez` → gold `taveez` / pred `taviz`
- 1× `paehnun` → gold `paehnun` / pred `pehnon`
- 1× `ho ni` → gold `honi` / pred `ho nahi`
- 1× `ik` → gold `ik` / pred `ek`
- 1× `ahmed` → gold `ahmed` / pred `ahmad`
- 1× `garhi` → gold `garhi` / pred `gari`
- 1× `rakhyain` → gold `rakhyain` / pred `rakhein`
- 1× `mulaqaat` → gold `mulaqaat` / pred `mulaqat`
- 1× `arsad` → gold `arsad` / pred `arsaad`
- 1× `dunyavi` → gold `dunyavi` / pred `duniavi`
- 1× `gi` → gold `gi` / pred `ji`
- 1× `l` → gold `l` / pred `le`
- 1× `mam` → gold `mam` / pred `mamu`

### Top wrong_fix (noisy → gold / pred)

- 17× `han` → gold `hai` / pred `hain`
- 3× `intne` → gold `itni` / pred `itne`
- 3× `wo` → gold `who` / pred `woh`
- 2× `thay` → gold `they` / pred `the`
- 2× `hoo` → gold `ho` / pred `hoon`
- 1× `awwlaaa` → gold `awwla` / pred `awla`
- 1× `ase` → gold `ise` / pred `aise`
- 1× `asman` → gold `asma` / pred `aasman`
- 1× `gata` → gold `jata` / pred `gaata`
- 1× `daikha` → gold `dikha` / pred `dekha`
- 1× `dekhaoo` → gold `dikhao` / pred `dekho`
- 1× `pessay` → gold `paise` / pred `psey`
- 1× `jar` → gold `ja` / pred `jaar`
- 1× `liayyy` → gold `liya` / pred `liye`
- 1× `forom` → gold `from` / pred `form`
- 1× `me` → gold `mein` / pred `main`
- 1× `ayashiyooo` → gold `ayashiyo` / pred `ayashiyoo`
- 1× `ari` → gold `aa rahi` / pred `aari`
- 1× `bae` → gold `bhai` / pred `baaye`
- 1× `ldko` → gold `larkon` / pred `ldkon`
- 1× `pohnachne` → gold `pahunchane` / pred `pahunchne`
- 1× `patt` → gold `pat` / pred `patse`
- 1× `luttairy` → gold `lutere` / pred `luttery`
- 1× `hun ge` → gold `honge` / pred `hoon ge`
- 1× `han yai` → gold `hai` / pred `hain`

## Worst 25 rows (by char edits)

**sn-00438** char_edits=14 CER=0.1069 WER=0.3214 tags=-
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- pred:  `allah pak tum ko aur jis jis ne sath diya sab ko jehnam dar kare gharesb se roti cheeni kaplogo ke peeete nahi bharty sharum karo`

**sn-18778** char_edits=13 CER=0.066 WER=0.2059 tags=-
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- pred:  `2001 mein unhein aqwam e muttahida ke tariqati fund baraii khawateen ki taraf se millennium prize yaani ahzaaray ke inaam aise nawaza gea. 2002 mein aasman jahangir ko lisl and leo eitinger prize mila.`
- llm:   `2001 mein unhein aqwam e muttahida ke tariqati fund baraii khaatween ki taraf se millennium prize yaani ahzaaray ke inaam aise nawaza gaaye. 2002 mein asman jahangir ko lisl and leo eitinger prize mila.`

**sn-10155** char_edits=11 CER=0.078 WER=0.2857 tags=-
- noisy: `bs b karo ab esss kanjri koo daikha dekha ky gussa na dilwao. flood walo koo dekhaoo udhar pessay lagtay idhar sy mall miltaa rating too nahi milni.`
- gold:  `bas bhi karo ab is kanjri ko dikha dikha ke gussa na dilwao. flood walo ko dikhao udhar paise lagte idhar se maal milta rating to nahi milni.`
- pred:  `bas bhi karo ab is kanjri koo dekha dekha ke gussa na dilwao. flood walo koo dekho udhar psey lagte idhar se mall miltaa rating to nahi milni.`
- llm:   `bas bhi karo ab es kanjri koo dekha dekha ke gussa na dilwao. flood walo koo dekho udhar psey lagte idhar se mall miltaa rating to nahi milni.`

**sn-03095** char_edits=11 CER=0.44 WER=1.2 tags=-
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- pred:  `main ne jhum mane jhum jhum`

**sn-12847** char_edits=10 CER=0.0641 WER=0.1667 tags=-
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- pred:  `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gaata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- llm:   `labaik ya rasool allah. ke gilson nain sirf pani pilaya gaata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labaik ya rasool allah.`

**sn-16718** char_edits=10 CER=0.0813 WER=0.3043 tags=-
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- pred:  `hakeem sahab allah tallaapko jazay khair de saalo se amal duye sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`
- llm:   `hakeem sahab allah tallaapko jazay khair de salo se amal duye sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`

**sn-05369** char_edits=9 CER=0.0891 WER=0.1818 tags=-
- noisy: `mulk ko loot ky it hmarey taxes se yehe krsakty yai log ab ghareeb awam ko to taraqi deney se rhe..`
- gold:  `mulk ko loot ke yeh hamare taxes se yahi kar sakte yeh log ab ghareeb awam ko to taraqi dene se rahe.`
- pred:  `mulk ko loot ke it hamare taxes se yahi krsakty yeh log ab gharayee awam ko to taraqi dene se rahe.`
- llm:   `mulk ko loot ke it hamarey taxes se yahi krsakty yeh log ab gharayee awam ko to taraqi dene se rahe.`

**sn-15735** char_edits=9 CER=0.1698 WER=0.4167 tags=['dropped_words']
- noisy: `aus ko to hidayat agi magerapko abhi tak na ai`
- gold:  `us ko to hidayat aa gayi magar aapko abhi tak na aayi`
- pred:  `aus ko to hidayat aage mageerapko abhi tak na aayi`

**sn-02003** char_edits=9 CER=0.06 WER=0.1613 tags=-
- noisy: `drame . koe yai to pauchay in sy k. intne nafrat hoo kyu rahe hai army sy logo ko .. dramay bazi hai.. shahedon ka naam laga kar apni sisasat kar rahay hain`
- gold:  `drame. koi yeh to poochhe in se ke. itni nafrat ho kyun rahi hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni siyasat kar rahe hain`
- pred:  `drame. koi yeh to puchaye in se ke. itne nafrat hoon kyun rahe hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni sisasat kar rahe hain`

**sn-11684** char_edits=8 CER=0.0457 WER=0.1875 tags=-
- noisy: `be hayai or behodgi or galat paigam ko pormote karni walo or logo tak pohnachne wale sab gunhagar hongi dunyavi shohrat ky liye karti ho wo dunya jisne fana ho jana hai`
- gold:  `be hayai aur behodgi aur galat paigham ko promote karne walo aur logo tak pahunchane wale sab gunahgar honge dunyavi shohrat ke liye karti ho woh duniya jisne fana ho jana hai`
- pred:  `be hayai aur behodgi aur galat paigham ko pormote karni walo aur logo tak pahunchne wale sab gunhagar hongi duniavi shohrat ke liye karti ho woh duniya jisne fana ho jana hai`

**sn-15374** char_edits=8 CER=0.1111 WER=0.4 tags=-
- noisy: `karachi ponch jao mil jaye gi# ya quetta sa ncpa utha ky modify karlo`
- gold:  `karachi pahunch jao mil jaye gi #ya quetta se ncpa utha ke modify kar lo`
- pred:  `karachi ponch jao mil jaye ji# ya quetta sa ncpa utha ke modify karlo`
- llm:   `karachi ponch jao mil jaye ji # ya quetta sa ncpa utha ke modify karlo`

**sn-24865** char_edits=8 CER=0.1633 WER=0.4 tags=-
- noisy: `ya orat han e batmez or achi ni lag rahe`
- gold:  `yeh aurat hai hi badtameez aur achi nahi lag rahe`
- pred:  `ya aurat hain e batmez aur achi nahi lag rahe`

**sn-04145** char_edits=8 CER=0.1194 WER=0.3571 tags=-
- noisy: `na jani smajh he ni ata kyun yai apash me he ladte rahiti hai`
- gold:  `na jane samajh hi nahi aata kyun yeh aapas mein hi ladte rehte hain`
- pred:  `na jani smajh hi nahi aata kyun yeh apash mein hi ladte rahiti hai`

**sn-22994** char_edits=8 CER=0.0563 WER=0.1333 tags=-
- noisy: `yra is aunty ki bt ghoar sy suni is aunty ki jahalat ka andaza is bt sy lagaya jata hai ky yai sarak ko sarak bol ri hai . wtf pathwaris`
- gold:  `yaar is aunty ki baat ghoar se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarak ko sarak bol rahi hai. wtf pathwaris`
- pred:  `yaar is aunty ki baat ghora se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarkar ko sarkar bol ri hai. wtf pathwaris`

**sn-23810** char_edits=8 CER=0.0909 WER=0.3333 tags=-
- noisy: `yah hamara ilaka han yah par exident aam han in ko ibrat naak anjam da lakin kra kon`
- gold:  `yeh hamara ilaqa hai yahan par exident aam hai in ko ibrat naak anjam da lekin kare kaun`
- pred:  `yeh hamara ilaka hain yeh par exident aam hain in ko ibrat nak anjam da lekin kara kaun`
- llm:   `yeh hamara ilaka hain yeh par exident aam hain in ko ibrat nak anjam da lekin kyaon`

**sn-07947** char_edits=8 CER=0.0808 WER=0.2381 tags=['dropped_words']
- noisy: `yai galat hai bakri ky naam prapbakre ky chote se bachy ko ziba krhe ho sharam ani chahiye`
- gold:  `yeh galat hai bakri ke naam par aap bakre ke chote se bache ko ziba kar rahe ho sharam aani chahiye`
- pred:  `yeh galat hai bakri ke naam prapbakre ke chote se bache ko ziba krhe ho sharam aani chahiye`

**sn-14587** char_edits=8 CER=0.1212 WER=0.3077 tags=-
- noisy: `inho ny kaano nafiz karni walo ke saath kae kaam anjam deay hain`
- gold:  `inhon ne qanoon nafiz karne walon ke sath kai kaam anjam diye hain`
- pred:  `inhon ne kaano nafiz karni walo ke sath ke kaam anjam diye hain`
- llm:   `inhon ne kaano nafiz karni walo ke sath ke kaam anjaam diye hain`

**sn-19268** char_edits=8 CER=0.16 WER=0.3333 tags=-
- noisy: `ab ismay bet kar chrsey piyengy hamari muhafiz`
- gold:  `ab is mein baith kar charas piyenge hamari muhafiz`
- pred:  `ab is mein bet kar chrsey piyengy hamari muhafiz`

**sn-24548** char_edits=8 CER=0.0833 WER=0.3684 tags=-
- noisy: `....main karta hun urdupoint walo sa baat ...tara be intero karh .tu be barha badmash bana huwa hai`
- gold:  `. main karta hoon urdupoint walo se baat. tera bhi intero karh. tu bhi bara badmash bana hua hai`
- pred:  `. main karta hoon urdupoint walo sa baat. tara be intero karh.tu be barha badmash bana hua hai`

**sn-03651** char_edits=7 CER=0.0886 WER=0.2632 tags=-
- noisy: `yo to bahut galat haiii kayo ki 1se2 to think haiii par 4 bahut galat ho raha haiiii`
- gold:  `yeh to bohat galat hai kyunki 1 se 2 to think hai par 4 bohat galat ho raha hai`
- pred:  `yo to bohat galat hai kayo ki 1se2 to think hai par 4 bohat galat ho raha hai`
- llm:   `yo to bohat galat hai keun ki 1se2 to think hai par 4 bohat galat ho raha hai`

**sn-25310** char_edits=7 CER=0.14 WER=0.4 tags=-
- noisy: `comment daknaka liya kon kon aya han like har`
- gold:  `comment dekhne ke liye kaun kaun aaya hai like har`
- pred:  `comment daknaka liya kaun kaun aaya hain like har`

**sn-20254** char_edits=7 CER=0.1346 WER=0.5455 tags=['dropped_words']
- noisy: `jeetne baar suno utne baar or suneko mankarta he`
- gold:  `jitni baar suno utni baar aur sunne ko man karta hai`
- pred:  `jeetne baar suno utne baar aur suneko mankarta hai`

**sn-05790** char_edits=7 CER=0.0619 WER=0.25 tags=-
- noisy: `yai mulvi ni han jhony sins ka najayz beta han jo ke zina ko aam krwani ke leye nikah ko mushkil bana raha han`
- gold:  `yeh mulvi nahi hai jhony sins ka najayz beta hai jo ke zina ko aam karwane ke liye nikah ko mushkil bana raha hai`
- pred:  `yeh mulwi nahi hain jhone sins ka najayz beta hain jo ke zina ko aam krwani ke liye nikah ko mushkil bana raha hain`

**sn-22963** char_edits=7 CER=0.0483 WER=0.1481 tags=-
- noisy: `yai masom logo ki mhbtain han jo aaj chote choti khushiyan dati han dosron ko. allah is ko khush rakhy. allah ky ghar koe kumter nahi hai`
- gold:  `yeh masoom logo ki mohabbatein hain jo aaj choti choti khushiyan deti hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`
- pred:  `yeh masoom logo ki mohbatin hain jo aaj chote chhote khushiyan dati hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`
- llm:   `yeh masoom logo ki mohbatin hain jo aaj chhote chhote khushiyan dati hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`

**sn-14217** char_edits=6 CER=0.1017 WER=0.3333 tags=-
- noisy: `ap bhaut zatke dete ho jeetna ipl nahi deta thaak te nahi ho`
- gold:  `aap bohat jhatke dete ho jitna ipl nahi deta thakte nahi ho`
- pred:  `aap bohat zatke dete ho jeetna ipl nahi deta thaak te nahi ho`

## vs rules: 30 rows better, 59 rows worse, 208 equal

### Largest regressions vs rules (top 25)

**sn-18778** +8 char edits
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- rules: `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 mein aasman jahangir ko lisl and leo eitinger prize mila.`
- hybrid: `2001 mein unhein aqwam e muttahida ke tariqati fund baraii khawateen ki taraf se millennium prize yaani ahzaaray ke inaam aise nawaza gea. 2002 mein aasman jahangir ko lisl and leo eitinger prize mila.`

**sn-10354** +4 char edits
- noisy: `taveez banake main paehnun tujhe......`
- gold:  `taveez banake main paehnun tujhe.`
- rules: `taveez banake mein paehnun tujhe.`
- hybrid: `taviz banake mein pehnon tujhe.`

**sn-27728** +4 char edits
- noisy: `face itna gora he gaad kitni pyari or gori hogi..`
- gold:  `face itna gora hi gaad kitni pyari aur gori hogi.`
- rules: `face itna gora hi gaad kitni pyari aur gori hogi.`
- hybrid: `face itna gora hi gad kitni pyari aur gori ho gayi.`

**sn-22994** +3 char edits
- noisy: `yra is aunty ki bt ghoar sy suni is aunty ki jahalat ka andaza is bt sy lagaya jata hai ky yai sarak ko sarak bol ri hai . wtf pathwaris`
- gold:  `yaar is aunty ki baat ghoar se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarak ko sarak bol rahi hai. wtf pathwaris`
- rules: `yra is aunty ki baat ghoar se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarak ko sarak bol ri hai. wtf pathwaris`
- hybrid: `yaar is aunty ki baat ghora se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarkar ko sarkar bol ri hai. wtf pathwaris`

**sn-19554** +3 char edits
- noisy: `finslly pohanch gye ic pas bh`
- gold:  `finslly pahunch gaye ic pas bhi`
- rules: `finslly pahunch gaye ic pas bhi`
- hybrid: `finasl pahunch gaye ic pas bhi`

**sn-03095** +3 char edits
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- rules: `mane jhum mane jhum jhum`
- hybrid: `main ne jhum mane jhum jhum`

**sn-11164** +2 char edits
- noisy: `jo orat gair mard par apni zeenat zahir karni ke liye daman ghasite`
- gold:  `jo aurat gair mard par apni zeenat zahir karne ke liye daman ghasite`
- rules: `jo aurat gair mard par apni zeenat zahir karni ke liye daman ghasite`
- hybrid: `jo aurat gair mard par apni zeenat zahir karni ke liye daman ghasitay`

**sn-11651** +2 char edits
- noisy: `duaon main yaad rakhyain ga plzzzzz wo kon sa pages jahan hazrat ji bat ho sakti hai`
- gold:  `duaon mein yaad rakhyain ga please woh kaun sa pages jahan hazrat ji baat ho sakti hai`
- rules: `duaon mein yaad rakhyain ga please woh kaun sa pages jahan hazrat ji baat ho sakti hai`
- hybrid: `duaon mein yaad rakhein ga please woh kaun sa pages jahan hazrat ji baat ho sakti hai`

**sn-23189** +2 char edits
- noisy: `bae koe fakhar ke baat nahi pakistan ma he asy kaam ky liya to urdu point bana hai .`
- gold:  `bhai koi fakhr ke baat nahi pakistan mein hi aise kaam ke liye to urdu point bana hai.`
- rules: `bae koi fakhr ke baat nahi pakistan mein hi aise kaam ke liya to urdu point bana hai.`
- hybrid: `baaye koi fakhr ke baat nahi pakistan mein hi aise kaam ke liya to urdu point bana hai.`

**sn-00438** +2 char edits
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- rules: `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare gharesb se roti chen kaplogo ke peet nahi bhrty sharum karo`
- hybrid: `allah pak tum ko aur jis jis ne sath diya sab ko jehnam dar kare gharesb se roti cheeni kaplogo ke peeete nahi bharty sharum karo`

**sn-14715** +2 char edits
- noisy: `humen to sirf aapse mulakat karni hai`
- gold:  `hamein to sirf aap se mulakat karni hai`
- rules: `hamein to sirf aap se mulakat karni hai`
- hybrid: `hamein to sirf aap se mulk at karni hai`

**sn-09634** +2 char edits
- noisy: `yai wakhra phuddu banata rehta hai`
- gold:  `yeh wakhra phuddu banata rehta hai`
- rules: `yeh wakhra phuddu banata rehta hai`
- hybrid: `yeh wakhra phudi banata rehta hai`

**sn-17006** +2 char edits
- noisy: `asman se gira khajoor ma. atka.. doodh ka doodh pani ka pani... dane dane par likha han khanay wale ka naam... thali. ka. baingan.... daal. ma. kuch kala han`
- gold:  `aasman se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hai khane wale ka naam. thali. ka. baingan. daal. mein. kuch kala hai`
- rules: `aasman se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hain khane wale ka naam. thali. ka. baingan. daal. main. kuch kala hain`
- hybrid: `aasman se gira khajoor mein. aataka. doodh ka doodh pani ka pani. dane dane par likha hain khane wale ka naam. thali. ka. baingan. daal. main. kuch kala hain`

**sn-16718** +2 char edits
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- rules: `hakeem sahab allah tallaapko jazay khair de saalo se amal duay sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`
- hybrid: `hakeem sahab allah tallaapko jazay khair de saalo se amal duye sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`

**sn-05790** +2 char edits
- noisy: `yai mulvi ni han jhony sins ka najayz beta han jo ke zina ko aam krwani ke leye nikah ko mushkil bana raha han`
- gold:  `yeh mulvi nahi hai jhony sins ka najayz beta hai jo ke zina ko aam karwane ke liye nikah ko mushkil bana raha hai`
- rules: `yeh mulvi nahi hain jhony sins ka najayz beta hain jo ke zina ko aam krwani ke liye nikah ko mushkil bana raha hain`
- hybrid: `yeh mulwi nahi hain jhone sins ka najayz beta hain jo ke zina ko aam krwani ke liye nikah ko mushkil bana raha hain`

**sn-18152** +2 char edits
- noisy: `haye expectation pe pore utre bilal or fatima love their jodi again`
- gold:  `haye expectation pe poore utre bilal aur fatima love their jodi again`
- rules: `haye expectation pe poore utre bilal aur fatima love their jodi again`
- hybrid: `hai expectation pe poore utre bilal aur fatima love their jodi again`

**sn-21400** +2 char edits
- noisy: `chalo bhai shaheed ka manjan becho`
- gold:  `chalo bhai shaheed ka manjan becho`
- rules: `chalo bhai shaheed ka manjan becho`
- hybrid: `chalo bhai shaed ka manjan becho`

**sn-01725** +2 char edits
- noisy: `murtasim needs to change his gatekeeper, wo didn't know malik zubair entered the house. wo wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- gold:  `murtasim needs to change his gatekeeper, who didn't know malik zubair entered the house. who wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- rules: `murtasim needs to change his gatekeeper, woh didn't know malik zubair entered the house. woh wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- hybrid: `murtasim needs to change his gatekeeper, woh didn't know malik zubair entered the house. woh wasn't aware of marium escape. whohasnt inform murtasim that meerab hans left house alone. why is he there on gate`

**sn-16082** +2 char edits
- noisy: `shehzad roy tum bhi ajse nafrat ky qabil ho chukay ho bc`
- gold:  `shehzad roy tum bhi aaj se nafrat ke qabil ho chuke ho bc`
- rules: `shehzad roy tum bhi ajse nafrat ke qabil ho chuke ho bc`
- hybrid: `shahzad roy tum bhi aa jaise nafrat ke qabil ho chuke ho bc`

**sn-10315** +2 char edits
- noisy: `jinnah house to qaide azam ky nawase ka hai wapas karo unhay`
- gold:  `jinnah house to qaide azam ke nawase ka hai wapas karo unhein`
- rules: `jinnah house to qaide azam ke nawase ka hai wapas karo unhein`
- hybrid: `jinnah house to qadee azam ke nawase ka hai wapas karo unhein`

**sn-15805** +2 char edits
- noisy: `tumne yai resurch kab kya`
- gold:  `tumne yeh resurch kab kiya`
- rules: `tumne yeh resurch kab kiya`
- hybrid: `tumne yeh research kab kiya`

**sn-09636** +2 char edits
- noisy: `maam with due respect you look nice in minimal makeup. you are one of the actresses wo look beautiful in sober look, you are natuarly so donot overdo`
- gold:  `maam with due respect you look nice in minimal makeup. you are one of the actresses who look beautiful in sober look, you are natuarly so donot overdo`
- rules: `maam with due respect you look nice in minimal makeup. you are one of the actresses woh look beautiful in sober look, you are natuarly so donot overdo`
- hybrid: `maam with due respect you look nice in minimal makeup. you are one of the actresses woh look beautiful in sober look, you are natuarly so not overdo`

**sn-23226** +1 char edits
- noisy: `ouff kaccha kha jao ya khubsorat qadam chum lun apki yah qatilana adaen mar dalegi hamen husin hai apki khubsorat qadam`
- gold:  `ouff kaccha kha jao ya khoobsurat qadam chum lun aapki yeh qatilana adaen mar dalegi hamein husn hai aapki khoobsurat qadam`
- rules: `ouff kaccha kha jao ya khoobsurat qadam chum lun aapki yeh qatilana adaen mar dalegi hamein husin hai aapki khoobsurat qadam`
- hybrid: `ouff kachha kha jao ya khoobsurat qadam chum lun aapki yeh qatilana adaen mar dalegi hamein husin hai aapki khoobsurat qadam`

**sn-09989** +1 char edits
- noisy: `awwlaaa asees ma ny pehly audio suni the alhamra ma ab video b bohot achay`
- gold:  `awwla asees main ne pehle audio suni the alhamra mein ab video bhi bohat ache`
- rules: `awwla asees main ne pehle audio suni the alhamra mein ab video bhi bohat ache`
- hybrid: `awla asees main ne pehle audio suni the alhamra mein ab video bhi bohat ache`

**sn-12847** +1 char edits
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- rules: `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- hybrid: `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gaata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
