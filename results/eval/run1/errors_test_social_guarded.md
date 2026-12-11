# Errors: test_social / guarded

- rows: 297 · CER 0.0404 · WER 0.1382
- rows with any word error: 206
- share of all char edits from the worst 10 rows: **16.7%**; from the worst 10% (29 rows): **36.6%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 6 | 4.8% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 204 | 191 | 9 | 4 | 0 |
| over_corrected | 103 | 102 | 0 | 1 | 0 |
| wrong_fix | 127 | 118 | 8 | 1 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `karni` → gold `karne` / pred `karni`
- 4× `kya` → gold `kiya` / pred `kya`
- 3× `liya` → gold `liye` / pred `liya`
- 3× `hai` → gold `hain` / pred `hai`
- 3× `ai` → gold `aayi` / pred `ai`
- 2× `labaik` → gold `labbaik` / pred `labaik`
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
- 1× `asman` → gold `asma` / pred `asman`
- 1× `seriall` → gold `serial` / pred `seriall`
- 1× `labi` → gold `lambi` / pred `labi`
- 1× `kaha` → gold `kahan` / pred `kaha`
- 1× `chotiya` → gold `chutiya` / pred `chotiya`
- 1× `c` → gold `si` / pred `c`

### Top over_corrected (noisy → gold / pred)

- 6× `kya` → gold `kya` / pred `kiya`
- 5× `main` → gold `main` / pred `mein`
- 2× `yani` → gold `yani` / pred `yaani`
- 2× `tamam` → gold `tamam` / pred `tamaam`
- 2× `jeo` → gold `jeo` / pred `ji`
- 2× `faiz` → gold `faiz` / pred `fez`
- 2× `zaleel` → gold `zaleel` / pred `zalal`
- 1× `kaccha` → gold `kaccha` / pred `kachha`
- 1× `haraam` → gold `haraam` / pred `harraam`
- 1× `tarqiati` → gold `tarqiati` / pred `tariqati`
- 1× `barae` → gold `barae` / pred `baraii`
- 1× `ahazarey` → gold `ahazarey` / pred `ahzaaray`
- 1× `raah` → gold `raah` / pred `raha`
- 1× `ghasite` → gold `ghasite` / pred `ghasitay`
- 1× `bagawaton` → gold `bagawaton` / pred `begawaton`
- 1× `jaali` → gold `jaali` / pred `jaldi`
- 1× `var` → gold `var` / pred `waah`
- 1× `karongi` → gold `karongi` / pred `karungi`
- 1× `he` → gold `he` / pred `hi`
- 1× `lagtain` → gold `lagtain` / pred `lagtein`
- 1× `taveez` → gold `taveez` / pred `taviz`
- 1× `paehnun` → gold `paehnun` / pred `pehnon`
- 1× `ho ni` → gold `honi` / pred `ho nahi`
- 1× `ik` → gold `ik` / pred `ek`
- 1× `ahmed` → gold `ahmed` / pred `ahmad`

### Top wrong_fix (noisy → gold / pred)

- 17× `han` → gold `hai` / pred `hain`
- 3× `intne` → gold `itni` / pred `itne`
- 3× `wo` → gold `who` / pred `woh`
- 2× `husin` → gold `husn` / pred `hasin`
- 2× `hoo` → gold `ho` / pred `hoon`
- 2× `ma` → gold `maa` / pred `mein`
- 1× `thay` → gold `they` / pred `the`
- 1× `thay` → gold `they` / pred `tha`
- 1× `awwlaaa` → gold `awwla` / pred `awla`
- 1× `khawateeen` → gold `khawateen` / pred `khaatween`
- 1× `ase` → gold `ise` / pred `aise`
- 1× `gea` → gold `gaya` / pred `gaaye`
- 1× `gata` → gold `jata` / pred `gaata`
- 1× `esss` → gold `is` / pred `es`
- 1× `daikha` → gold `dikha` / pred `dekha`
- 1× `dekhaoo` → gold `dikhao` / pred `dekho`
- 1× `pessay` → gold `paise` / pred `psey`
- 1× `jar` → gold `ja` / pred `jaar`
- 1× `kayo ki` → gold `kyunki` / pred `keun ki`
- 1× `fasila` → gold `faasla` / pred `fasla`
- 1× `liayyy` → gold `liya` / pred `liye`
- 1× `intaqal` → gold `inteqal` / pred `intiqal`
- 1× `siriyel` → gold `serial` / pred `seriel`
- 1× `forom` → gold `from` / pred `form`
- 1× `waqeya` → gold `waqia` / pred `waqea`

## Worst 25 rows (by char edits)

**sn-02664** char_edits=16 CER=0.1739 WER=0.4 tags=- guard=ok
- noisy: `phir drmyan main mny sheesha rakh deya lanat reflect ho kappe chli gai#achasorrybye`
- gold:  `phir darmiyan mein main ne sheesha rakh diya lanat reflect ho kappe chali gayi #achasorrybye`
- pred:  `phir drmyan mein munh shayad rakh diya lanat reflect ho kapre chli gayi #achasorrybye`

**sn-18778** char_edits=14 CER=0.0711 WER=0.2353 tags=- guard=ok
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- pred:  `2001 mein unhein aqwam e muttahida ke tariqati fund baraii khaatween ki taraf se millennium prize yaani ahzaaray ke inaam aise nawaza gaaye. 2002 mein asman jahangir ko lisl and leo eitinger prize mila.`

**sn-00438** char_edits=14 CER=0.1069 WER=0.3214 tags=- guard=ok
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- pred:  `allah pak tum ko aur jis jis ne sath diya sab ko jehnam dar kare gharesb se roti cheeni kaplogo ke peeete nahi bharty sharum karo`

**sn-23810** char_edits=14 CER=0.1591 WER=0.3889 tags=- guard=ok
- noisy: `yah hamara ilaka han yah par exident aam han in ko ibrat naak anjam da lakin kra kon`
- gold:  `yeh hamara ilaqa hai yahan par exident aam hai in ko ibrat naak anjam da lekin kare kaun`
- pred:  `yeh hamara ilaka hain yeh par exident aam hain in ko ibrat nak anjam da lekin kyaon`

**sn-12847** char_edits=12 CER=0.0769 WER=0.2333 tags=- guard=ok
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- pred:  `labaik ya rasool allah. ke gilson nain sirf pani pilaya gaata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labaik ya rasool allah.`

**sn-10155** char_edits=12 CER=0.0851 WER=0.3214 tags=- guard=ok
- noisy: `bs b karo ab esss kanjri koo daikha dekha ky gussa na dilwao. flood walo koo dekhaoo udhar pessay lagtay idhar sy mall miltaa rating too nahi milni.`
- gold:  `bas bhi karo ab is kanjri ko dikha dikha ke gussa na dilwao. flood walo ko dikhao udhar paise lagte idhar se maal milta rating to nahi milni.`
- pred:  `bas bhi karo ab es kanjri koo dekha dekha ke gussa na dilwao. flood walo koo dekho udhar psey lagte idhar se mall miltaa rating to nahi milni.`

**sn-05539** char_edits=11 CER=0.2245 WER=0.4 tags=- guard=ok
- noisy: `kah kon ra khbrdar mary bhai ko kuch kaha tu`
- gold:  `keh kaun raha khabardar mere bhai ko kuch kaha tu`
- pred:  `kaun na ra khbrdar mere bhai ko kuch kaha tu`

**sn-16718** char_edits=11 CER=0.0894 WER=0.3478 tags=- guard=ok
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- pred:  `hakeem sahab allah tallaapko jazay khair de salo se amal duye sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`

**sn-03095** char_edits=11 CER=0.44 WER=1.2 tags=- guard=ok
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- pred:  `main ne jhum mane jhum jhum`

**sn-05369** char_edits=10 CER=0.099 WER=0.2273 tags=- guard=ok
- noisy: `mulk ko loot ky it hmarey taxes se yehe krsakty yai log ab ghareeb awam ko to taraqi deney se rhe..`
- gold:  `mulk ko loot ke yeh hamare taxes se yahi kar sakte yeh log ab ghareeb awam ko to taraqi dene se rahe.`
- pred:  `mulk ko loot ke it hamarey taxes se yahi krsakty yeh log ab gharayee awam ko to taraqi dene se rahe.`

**sn-15735** char_edits=9 CER=0.1698 WER=0.4167 tags=['dropped_words'] guard=ok
- noisy: `aus ko to hidayat agi magerapko abhi tak na ai`
- gold:  `us ko to hidayat aa gayi magar aapko abhi tak na aayi`
- pred:  `aus ko to hidayat aage mageerapko abhi tak na aayi`

**sn-02003** char_edits=9 CER=0.06 WER=0.1613 tags=- guard=ok
- noisy: `drame . koe yai to pauchay in sy k. intne nafrat hoo kyu rahe hai army sy logo ko .. dramay bazi hai.. shahedon ka naam laga kar apni sisasat kar rahay hain`
- gold:  `drame. koi yeh to poochhe in se ke. itni nafrat ho kyun rahi hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni siyasat kar rahe hain`
- pred:  `drame. koi yeh to puchaye in se ke. itne nafrat hoon kyun rahe hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni sisasat kar rahe hain`

**sn-14587** char_edits=9 CER=0.1364 WER=0.3846 tags=- guard=ok
- noisy: `inho ny kaano nafiz karni walo ke saath kae kaam anjam deay hain`
- gold:  `inhon ne qanoon nafiz karne walon ke sath kai kaam anjam diye hain`
- pred:  `inhon ne kaano nafiz karni walo ke sath ke kaam anjaam diye hain`

**sn-11684** char_edits=8 CER=0.0457 WER=0.1875 tags=- guard=ok
- noisy: `be hayai or behodgi or galat paigam ko pormote karni walo or logo tak pohnachne wale sab gunhagar hongi dunyavi shohrat ky liye karti ho wo dunya jisne fana ho jana hai`
- gold:  `be hayai aur behodgi aur galat paigham ko promote karne walo aur logo tak pahunchane wale sab gunahgar honge dunyavi shohrat ke liye karti ho woh duniya jisne fana ho jana hai`
- pred:  `be hayai aur behodgi aur galat paigham ko pormote karni walo aur logo tak pahunchne wale sab gunhagar hongi duniavi shohrat ke liye karti ho woh duniya jisne fana ho jana hai`

**sn-24865** char_edits=8 CER=0.1633 WER=0.4 tags=- guard=ok
- noisy: `ya orat han e batmez or achi ni lag rahe`
- gold:  `yeh aurat hai hi badtameez aur achi nahi lag rahe`
- pred:  `ya aurat hain e batmez aur achi nahi lag rahe`

**sn-16092** char_edits=8 CER=0.0482 WER=0.1212 tags=- guard=ok
- noisy: `allah ka shukar hai hum india main allah kaay pas jakar itna too zaroor jawab daay sakeyngay ki hum hindu hukmarani main thay per hamari aurto naay yai galeech pan nahi kiya.....`
- gold:  `allah ka shukar hai hum india mein allah ke pas ja kar itna to zaroor jawab de sakenge ki hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kiya.`
- pred:  `allah ka shukar hai hum india mein allah kaay pas ja kar itna to zaroor jawab dae sakeyngay ke hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kiya.`

**sn-04145** char_edits=8 CER=0.1194 WER=0.3571 tags=- guard=ok
- noisy: `na jani smajh he ni ata kyun yai apash me he ladte rahiti hai`
- gold:  `na jane samajh hi nahi aata kyun yeh aapas mein hi ladte rehte hain`
- pred:  `na jani smajh hi nahi aata kyun yeh apash mein hi ladte rahiti hai`

**sn-22994** char_edits=8 CER=0.0563 WER=0.1333 tags=- guard=ok
- noisy: `yra is aunty ki bt ghoar sy suni is aunty ki jahalat ka andaza is bt sy lagaya jata hai ky yai sarak ko sarak bol ri hai . wtf pathwaris`
- gold:  `yaar is aunty ki baat ghoar se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarak ko sarak bol rahi hai. wtf pathwaris`
- pred:  `yaar is aunty ki baat ghora se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarkar ko sarkar bol ri hai. wtf pathwaris`

**sn-07947** char_edits=8 CER=0.0808 WER=0.2381 tags=['dropped_words'] guard=ok
- noisy: `yai galat hai bakri ky naam prapbakre ky chote se bachy ko ziba krhe ho sharam ani chahiye`
- gold:  `yeh galat hai bakri ke naam par aap bakre ke chote se bache ko ziba kar rahe ho sharam aani chahiye`
- pred:  `yeh galat hai bakri ke naam prapbakre ke chote se bache ko ziba krhe ho sharam aani chahiye`

**sn-19268** char_edits=8 CER=0.16 WER=0.3333 tags=- guard=ok
- noisy: `ab ismay bet kar chrsey piyengy hamari muhafiz`
- gold:  `ab is mein baith kar charas piyenge hamari muhafiz`
- pred:  `ab is mein bet kar chrsey piyengy hamari muhafiz`

**sn-06266** char_edits=8 CER=0.08 WER=0.15 tags=- guard=ok
- noisy: `banda copy karay too kise izzatdar insaan ki karay .ak behaya ki naqal kar ky zaleel hi hota hai banda ..`
- gold:  `banda copy kare to kisi izzatdar insaan ki kare. ek behaya ki naqal kar ke zaleel hi hota hai banda.`
- pred:  `banda copy kare to kisi izzatdar insaan ki kare.ak behaya ki naqal kar ke zalalifhi hi hota hai banda.`

**sn-24548** char_edits=8 CER=0.0833 WER=0.3684 tags=- guard=ok
- noisy: `....main karta hun urdupoint walo sa baat ...tara be intero karh .tu be barha badmash bana huwa hai`
- gold:  `. main karta hoon urdupoint walo se baat. tera bhi intero karh. tu bhi bara badmash bana hua hai`
- pred:  `. main karta hoon urdupoint walo sa baat. tara be intero karh.tu be barha badmash bana hua hai`

**sn-22963** char_edits=8 CER=0.0552 WER=0.1481 tags=- guard=ok
- noisy: `yai masom logo ki mhbtain han jo aaj chote choti khushiyan dati han dosron ko. allah is ko khush rakhy. allah ky ghar koe kumter nahi hai`
- gold:  `yeh masoom logo ki mohabbatein hain jo aaj choti choti khushiyan deti hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`
- pred:  `yeh masoom logo ki mohbatin hain jo aaj chhote chhote khushiyan dati hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`

**sn-04056** char_edits=7 CER=0.1077 WER=0.3571 tags=- guard=ok
- noisy: `wah kamal kardeya jeo ny kya darama kya song kya story thanks jeo`
- gold:  `wah kamal kar diya jeo ne kya drama kya song kya story thanks jeo`
- pred:  `wah kamal kar diya ji ne kiya drama kiya song kiya story thanks ji`

**sn-25310** char_edits=7 CER=0.14 WER=0.4 tags=- guard=ok
- noisy: `comment daknaka liya kon kon aya han like har`
- gold:  `comment dekhne ke liye kaun kaun aaya hai like har`
- pred:  `comment daknaka liya kaun kaun aaya hain like har`

## vs rules: 28 rows better, 109 rows worse, 160 equal

### Largest regressions vs rules (top 25)

**sn-02664** +12 char edits
- noisy: `phir drmyan main mny sheesha rakh deya lanat reflect ho kappe chli gai#achasorrybye`
- gold:  `phir darmiyan mein main ne sheesha rakh diya lanat reflect ho kappe chali gayi #achasorrybye`
- rules: `phir drmyan mein main ne sheesha rakh diya lanat reflect ho kappe chli gayi#achasorrybye`
- guarded: `phir drmyan mein munh shayad rakh diya lanat reflect ho kapre chli gayi #achasorrybye`

**sn-18778** +9 char edits
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- rules: `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 mein aasman jahangir ko lisl and leo eitinger prize mila.`
- guarded: `2001 mein unhein aqwam e muttahida ke tariqati fund baraii khaatween ki taraf se millennium prize yaani ahzaaray ke inaam aise nawaza gaaye. 2002 mein asman jahangir ko lisl and leo eitinger prize mila.`

**sn-04056** +7 char edits
- noisy: `wah kamal kardeya jeo ny kya darama kya song kya story thanks jeo`
- gold:  `wah kamal kar diya jeo ne kya drama kya song kya story thanks jeo`
- rules: `wah kamal kar diya jeo ne kya drama kya song kya story thanks jeo`
- guarded: `wah kamal kar diya ji ne kiya drama kiya song kiya story thanks ji`

**sn-05362** +7 char edits
- noisy: `un ko to pakaren pakarna chayee`
- gold:  `un ko to pakaren pakarna chahiye`
- rules: `un ko to pakaren pakarna chahiye`
- guarded: `un ko to pakaren pakarna chee hai`

**sn-23810** +7 char edits
- noisy: `yah hamara ilaka han yah par exident aam han in ko ibrat naak anjam da lakin kra kon`
- gold:  `yeh hamara ilaqa hai yahan par exident aam hai in ko ibrat naak anjam da lekin kare kaun`
- rules: `yeh hamara ilaka hain yeh par exident aam hain in ko ibrat naak anjam da lekin kara kaun`
- guarded: `yeh hamara ilaka hain yeh par exident aam hain in ko ibrat nak anjam da lekin kyaon`

**sn-06266** +7 char edits
- noisy: `banda copy karay too kise izzatdar insaan ki karay .ak behaya ki naqal kar ky zaleel hi hota hai banda ..`
- gold:  `banda copy kare to kisi izzatdar insaan ki kare. ek behaya ki naqal kar ke zaleel hi hota hai banda.`
- rules: `banda copy kare to kisi izzatdar insaan ki kare.ek behaya ki naqal kar ke zaleel hi hota hai banda.`
- guarded: `banda copy kare to kisi izzatdar insaan ki kare.ak behaya ki naqal kar ke zalalifhi hi hota hai banda.`

**sn-03148** +6 char edits
- noisy: `faiz ahmed faiz ka intaqal 20 november 1984 ko lahore main hua`
- gold:  `faiz ahmed faiz ka inteqal 20 november 1984 ko lahore mein hua`
- rules: `faiz ahmed faiz ka inteqal 20 november 1984 ko lahore mein hua`
- guarded: `fez ahmad fez ka intiqal 20 november 1984 ko lahore mein hua`

**sn-05539** +6 char edits
- noisy: `kah kon ra khbrdar mary bhai ko kuch kaha tu`
- gold:  `keh kaun raha khabardar mere bhai ko kuch kaha tu`
- rules: `kah kaun ra khbrdar mere bhai ko kuch kaha tu`
- guarded: `kaun na ra khbrdar mere bhai ko kuch kaha tu`

**sn-10853** +4 char edits
- noisy: `ubqari buhat acha name hyapko koe problem hai`
- gold:  `ubqari bohat acha name hai aapko koi problem hai`
- rules: `ubqari bohat acha name hai aapko koi problem hai`
- guarded: `ubqari bohat acha name hyapko koi problem hai`

**sn-10354** +4 char edits
- noisy: `taveez banake main paehnun tujhe......`
- gold:  `taveez banake main paehnun tujhe.`
- rules: `taveez banake mein paehnun tujhe.`
- guarded: `taviz banake mein pehnon tujhe.`

**sn-16092** +4 char edits
- noisy: `allah ka shukar hai hum india main allah kaay pas jakar itna too zaroor jawab daay sakeyngay ki hum hindu hukmarani main thay per hamari aurto naay yai galeech pan nahi kiya.....`
- gold:  `allah ka shukar hai hum india mein allah ke pas ja kar itna to zaroor jawab de sakenge ki hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kiya.`
- rules: `allah ka shukar hai hum india mein allah ke pas ja kar itna to zaroor jawab de sakeyngay ki hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kya.`
- guarded: `allah ka shukar hai hum india mein allah kaay pas ja kar itna to zaroor jawab dae sakeyngay ke hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kiya.`

**sn-07869** +4 char edits
- noisy: `tume ek insaan 6oa 6oa prny ka kahta raha tum cot order ke bat kartay rahy... to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- gold:  `tumhe ek insaan 6oa 6oa parhne ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- rules: `tumhe ek insaan 6oa 6oa prny ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- guarded: `tum ek insaan 6oa 6oa prny ka kahta raha tum cot order ke baat karte rahe. to bara order tha ya aien tum awam ko bewaqoof na samjho`

**sn-06250** +4 char edits
- noisy: `tari bhen ko lun maro kesi d chock ki pedash. ghandy kahndan ki ulood. vp0 bando na tari ma ko choda phier to paida huwa`
- gold:  `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp 0 bando na tari maa ko choda phir to paida hua`
- rules: `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp0 bando na tari maa ko choda phier to paida hua`
- guarded: `tari behen ko lun maro kaisi d chok ki pedash. ghandy khandan ki aulood. vp0 bando na tari mein ko choda phir to paida hua`

**sn-27728** +4 char edits
- noisy: `face itna gora he gaad kitni pyari or gori hogi..`
- gold:  `face itna gora hi gaad kitni pyari aur gori hogi.`
- rules: `face itna gora hi gaad kitni pyari aur gori hogi.`
- guarded: `face itna gora hi gad kitni pyari aur gori ho gayi.`

**sn-03434** +4 char edits
- noisy: `dj ki to kiyaaa hiii baat han na... very nyc`
- gold:  `dj ki to kya hi baat hai na. very nice`
- rules: `dj ki to kiya hi baat hain na. very nice`
- guarded: `dj ki to kiya hai hi baat hain na. very nice`

**sn-12847** +3 char edits
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- rules: `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- guarded: `labaik ya rasool allah. ke gilson nain sirf pani pilaya gaata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labaik ya rasool allah.`

**sn-19770** +3 char edits
- noisy: `pyar var kabhi kya phir bhi sad song sun ke emotional ho jata hun`
- gold:  `pyar var kabhi kiya phir bhi sad song sun ke emotional ho jata hoon`
- rules: `pyar var kabhi kya phir bhi sad song sun ke emotional ho jata hoon`
- guarded: `pyar waah kabhi kya phir bhi sad song sun ke emotional ho jata hoon`

**sn-18586** +3 char edits
- noisy: `muje too bhot begherat lagtain hain`
- gold:  `mujhe to bohat begairat lagtain hain`
- rules: `mujhe to bohat begairat lagtain hain`
- guarded: `mujhe to bohat begherat lagtein hain`

**sn-16718** +3 char edits
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- rules: `hakeem sahab allah tallaapko jazay khair de saalo se amal duay sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`
- guarded: `hakeem sahab allah tallaapko jazay khair de salo se amal duye sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`

**sn-22994** +3 char edits
- noisy: `yra is aunty ki bt ghoar sy suni is aunty ki jahalat ka andaza is bt sy lagaya jata hai ky yai sarak ko sarak bol ri hai . wtf pathwaris`
- gold:  `yaar is aunty ki baat ghoar se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarak ko sarak bol rahi hai. wtf pathwaris`
- rules: `yra is aunty ki baat ghoar se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarak ko sarak bol ri hai. wtf pathwaris`
- guarded: `yaar is aunty ki baat ghora se suni is aunty ki jahalat ka andaza is baat se lagaya jata hai ke yeh sarkar ko sarkar bol ri hai. wtf pathwaris`

**sn-13379** +3 char edits
- noisy: `bkl why wasting time`
- gold:  `bkl why wasting time`
- rules: `bkl why wasting time`
- guarded: `balki why wasting time`

**sn-17132** +3 char edits
- noisy: `vn000 hazar fi bandi isly aa rhy hai yai log`
- gold:  `vn 000 hazaar fi bandi is liye aa rahe hai yeh log`
- rules: `vn000 hazaar fi bandi is liye aa rahe hai yeh log`
- guarded: `vn000 hazaar fi bandi isle aa rahe hai yeh log`

**sn-19554** +3 char edits
- noisy: `finslly pohanch gye ic pas bh`
- gold:  `finslly pahunch gaye ic pas bhi`
- rules: `finslly pahunch gaye ic pas bhi`
- guarded: `finasl pahunch gaye ic pas bhi`

**sn-10315** +3 char edits
- noisy: `jinnah house to qaide azam ky nawase ka hai wapas karo unhay`
- gold:  `jinnah house to qaide azam ke nawase ka hai wapas karo unhein`
- rules: `jinnah house to qaide azam ke nawase ka hai wapas karo unhein`
- guarded: `jinnah house to qadee azam ke nawase ka hai waapas karo unhein`

**sn-03095** +3 char edits
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- rules: `mane jhum mane jhum jhum`
- guarded: `main ne jhum mane jhum jhum`
