# Errors: test_social / hybrid

- rows: 297 · CER 0.0412 · WER 0.1363
- rows with any word error: 197
- share of all char edits from the worst 10 rows: **16.5%**; from the worst 10% (29 rows): **38.0%**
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
| missed | 155 | 147 | 5 | 3 | 0 |
| over_corrected | 146 | 146 | 0 | 0 | 0 |
| wrong_fix | 128 | 120 | 6 | 2 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `karni` → gold `karne` / pred `karni`
- 5× `kya` → gold `kiya` / pred `kya`
- 3× `liya` → gold `liye` / pred `liya`
- 3× `hai` → gold `hain` / pred `hai`
- 2× `husin` → gold `husn` / pred `husin`
- 2× `honi` → gold `hone` / pred `honi`
- 2× `li` → gold `le` / pred `li`
- 2× `usi` → gold `use` / pred `usi`
- 2× `sa` → gold `se` / pred `sa`
- 2× `ya` → gold `yeh` / pred `ya`
- 2× `jhum` → gold `jhoom` / pred `jhum`
- 2× `lagte` → gold `lagti` / pred `lagte`
- 2× `kaam` → gold `kam` / pred `kaam`
- 2× `ai` → gold `aayi` / pred `ai`
- 2× `be` → gold `bhi` / pred `be`
- 1× `nawajy` → gold `nawaz` / pred `nawajy`
- 1× `gulaamo` → gold `ghulamo` / pred `gulaamo`
- 1× `labi` → gold `lambi` / pred `labi`
- 1× `kaha` → gold `kahan` / pred `kaha`
- 1× `andy` → gold `ande` / pred `andy`
- 1× `c` → gold `si` / pred `c`
- 1× `hain` → gold `hai` / pred `hain`
- 1× `dekha` → gold `dikha` / pred `dekha`
- 1× `pessay` → gold `paise` / pred `pessay`
- 1× `mall` → gold `maal` / pred `mall`

### Top over_corrected (noisy → gold / pred)

- 3× `zahir` → gold `zahir` / pred `zaahir`
- 2× `yani` → gold `yani` / pred `yaani`
- 2× `main` → gold `main` / pred `mein`
- 2× `par` → gold `par` / pred `har`
- 2× `faiz` → gold `faiz` / pred `faz`
- 2× `dono` → gold `dono` / pred `donon`
- 2× `zaban` → gold `zaban` / pred `zabaan`
- 2× `gah` → gold `gah` / pred `gaah`
- 2× `mazoor` → gold `mazoor` / pred `mazedar`
- 1× `ouff` → gold `ouff` / pred `uff`
- 1× `kaccha` → gold `kaccha` / pred `kachha`
- 1× `haraam` → gold `haraam` / pred `haram`
- 1× `tarqiati` → gold `tarqiati` / pred `tariqiyat`
- 1× `barae` → gold `barae` / pred `baraye`
- 1× `lisl` → gold `lisl` / pred `lasel`
- 1× `eitinger` → gold `eitinger` / pred `itinger`
- 1× `marda` → gold `marda` / pred `mardah`
- 1× `isea` → gold `isea` / pred `aisea`
- 1× `aana` → gold `aana` / pred `aaana`
- 1× `chatu` → gold `chatu` / pred `chaatu`
- 1× `ghasite` → gold `ghasite` / pred `ghasit hai`
- 1× `ast` → gold `ast` / pred `aast`
- 1× `jaali` → gold `jaali` / pred `jaldi`
- 1× `var` → gold `var` / pred `ver`
- 1× `dilwao` → gold `dilwao` / pred `dilwan`

### Top wrong_fix (noisy → gold / pred)

- 17× `han` → gold `hai` / pred `hain`
- 3× `intne` → gold `itni` / pred `itne`
- 3× `wo` → gold `who` / pred `woh`
- 2× `thay` → gold `they` / pred `the`
- 2× `gouk` → gold `jouq` / pred `goek`
- 2× `hoo` → gold `ho` / pred `hoon`
- 1× `begaerit` → gold `begairat` / pred `begairit`
- 1× `ase` → gold `ise` / pred `aise`
- 1× `asman` → gold `asma` / pred `aasman`
- 1× `nain` → gold `mein` / pred `nahi`
- 1× `gata` → gold `jata` / pred `gaya`
- 1× `tallah` → gold `taala` / pred `talah`
- 1× `daikha` → gold `dikha` / pred `dekha`
- 1× `dekhaoo` → gold `dikhao` / pred `dekho`
- 1× `karsatke` → gold `kar sakte` / pred `karastake`
- 1× `aha` → gold `raha` / pred `acha`
- 1× `kayo ki` → gold `kyunki` / pred `kayon ki`
- 1× `rae` → gold `rahi hai` / pred `rahe`
- 1× `haiaprehne` → gold `aap rehne` / pred `hainaprehne`
- 1× `liayyy` → gold `liya` / pred `liye`
- 1× `addi` → gold `adi` / pred `adadi`
- 1× `shoq` → gold `shauq` / pred `shaoq`
- 1× `me` → gold `mein` / pred `main`
- 1× `mlolvi` → gold `maulvi` / pred `maalowali`
- 1× `ayashiyooo` → gold `ayashiyo` / pred `aishiyao`

## Worst 25 rows (by char edits)

**sn-00438** char_edits=16 CER=0.1221 WER=0.3214 tags=-
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- pred:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnmay dar kare gharesib se roti chain kaplogon ke peeete nahi bhartee sharum karo`
- llm:   `allah pak tum ko aur jis jis ne sath diya sab ko jahnmay dar karein gharesib se roti chain kaplogon ke peeete nahi bhartee sharum karo`

**sn-17500** char_edits=15 CER=0.25 WER=0.5556 tags=-
- noisy: `hum peshawar kai log naturally allahhamdullilah pyaray hotai hai...`
- gold:  `hum peshawar ke log naturally alhamdulillah pyare hote hain.`
- pred:  `hum peshawar kayi log naturally allahh almehdulah pyare hoti hai.`

**sn-12847** char_edits=14 CER=0.0897 WER=0.1667 tags=-
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- pred:  `labbaik ya rasool allah. ke gilson nahi sirf pani pilaya gaya hai aur log goek dar goek allah talah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- llm:   `labaik ya rasool allah. ke gilson nahi sirf pani pilaya gaya hai aur log goek dar goek allah talah ki raza ki khatir aa rahe hain. labaik ya rasool allah.`

**sn-10155** char_edits=13 CER=0.0922 WER=0.25 tags=-
- noisy: `bs b karo ab esss kanjri koo daikha dekha ky gussa na dilwao. flood walo koo dekhaoo udhar pessay lagtay idhar sy mall miltaa rating too nahi milni.`
- gold:  `bas bhi karo ab is kanjri ko dikha dikha ke gussa na dilwao. flood walo ko dikhao udhar paise lagte idhar se maal milta rating to nahi milni.`
- pred:  `bas bhi karo ab is kanjri ko dekha dekha ke gussa na dilwan. flood walo ko dekho udhar pessay lagte idhar se mall miltaa rating to nahi milni.`
- llm:   `bas bhi karo ab is kanjri ko dekha dekha ke gussa na dilwan. flood walo ko dekho udhar paise lagte idhar se mall miltaa rating to nahi milni.`

**sn-08966** char_edits=12 CER=0.1579 WER=0.25 tags=-
- noisy: `khattak was once defense minister, now gives press conference in his defence.`
- gold:  `khatak was once defense minister, now gives press conference in his defence.`
- pred:  `khatkhak was once defense minister, now gais press conerssion in his defence.`
- llm:   `khatkhak was once daanveen minister, now gais press conerssion in his daanvein.`

**sn-00723** char_edits=12 CER=0.0597 WER=0.2778 tags=-
- noisy: `lanti wazeroazam aapka buland ho.....iqbal i wish altaf hussain iske zehreeli pappy ek gaal per phir doosray gaal per.....phir dakhtay kis ka zahir kaam kerta.....plz dafa hojaeee pakistanapkey baap oa nhi.`
- gold:  `lanati wazeroazam aapka buland ho. iqbal i wish altaf hussain iske zehreeli pappy ek gaal par phir doosre gaal par. phir dekhte kis ka zahir kaam karta. please dafa ho jaye pakistan aapke baap oa nahi.`
- pred:  `lanati wazoar azam aapka buland ho. iqbal i wish altaf hussain iske zahreeli pappy ek gaal par phir doosre gaal par. phir dekhte kisi ka zaahir kaam kartaa. please dafa hojae pakistanapkey baap oa nahi.`
- llm:   `lanati wazoar azam aapka buland ho. iqbal i wish altaf hussain iske zahreeli pappy ek gale par phir doosre gale par. phir dekhte kisi ka zaahir kaam kartaa. please dafa ho jaye pakistan apki baapoa nahi.`

**sn-18778** char_edits=11 CER=0.0558 WER=0.2059 tags=-
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- pred:  `2001 mein unhein aqwam e muttahida ke tariqiyat fund baraye khawateen ki taraf se millennium prize yaani ahazarey ke inaam aise nawaza gaya. 2002 mein aasman jahangir ko lasel and leo itinger prize mila.`
- llm:   `2001 mein unhain aqwam e muttahida ke tariqiyat fund baraye khwateen ki taraf se millennium prize yaani ahazarey ke inaam aise nawaza gaya. 2002 mein aasman jahangir ko lasel and lion itinger prize mila.`

**sn-05013** char_edits=11 CER=0.2444 WER=0.75 tags=-
- noisy: `makafat amal jasah karoh gah vasah bahroh gah`
- gold:  `makafat amal jasah karoh gah vasah bahroh gah`
- pred:  `mukafat amal jasa karoh gaah waseelah bahar gaah`

**sn-02003** char_edits=11 CER=0.0733 WER=0.1935 tags=-
- noisy: `drame . koe yai to pauchay in sy k. intne nafrat hoo kyu rahe hai army sy logo ko .. dramay bazi hai.. shahedon ka naam laga kar apni sisasat kar rahay hain`
- gold:  `drame. koi yeh to poochhe in se ke. itni nafrat ho kyun rahi hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni siyasat kar rahe hain`
- pred:  `drame. koi yeh to pauchay in se ke. itne nafrat hoon kyun rahe hai army se logo ko. drame bazi hai. shahidon ka naam laga kar apni sisaat kar rahe hain`
- llm:   `drame. koi yeh to pachchein se ke. itne nafrat hoon kyunki rahe hai army se logo ko. drame baazi hai. shahidon ka naam laga kar apni sisaat kar rahe hain`

**sn-03095** char_edits=11 CER=0.44 WER=1.2 tags=-
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- pred:  `main ne jhum mane jhum jhum`

**sn-10104** char_edits=10 CER=0.0862 WER=0.2174 tags=-
- noisy: `baba e mlolvi abdul haq ny urdu zaban ki asi khidmat anjam di jis ki missal dosri zaban ki tareekh main nahi milti`
- gold:  `baba e maulvi abdul haq ne urdu zaban ki aisi khidmat anjam di jis ki misaal doosri zaban ki tareekh mein nahi milti`
- pred:  `baba e maalowali abdul alhaq ne urdu zabaan ki aisi khidmaat anjam di jis ki misaal doosri zabaan ki tareekh mein nahi milti`
- llm:   `baba e maalowali abdul alhaq ne urdu zabaan ki aisi khidmaat anjaam di jis ke missal doosri zabaan ki tareekh mein nahi milti`

**sn-13840** char_edits=10 CER=0.0637 WER=0.2973 tags=-
- noisy: `because ek baar ek banda baisan fry kar raha tha lekin wo pakk nahi rahe the to us ny gusse me kaha ky "pako re", waha se is ka naam "pakora" ho gya.`
- gold:  `because ek baar ek banda baisan fry kar raha tha lekin woh pak nahi rahe the to us ne gusse mein kaha ke " pako re ", wahan se is ka naam " pakora " ho gaya.`
- pred:  `because ek baar ek bandah besan fry kar raha tha lekin woh pakn nahi rahe the to us ne gussa mein kaha ke "pakho re", wahan se is ka naam "pakora" ho gaya.`
- llm:   `because ek baar ek bandah besan fry kar raha tha lekin woh pakn nahi rahe thay to us ne gussa mein kaha ke " pakho re ", wahan se is ka naam " pakora " ho gaya.`

**sn-05369** char_edits=9 CER=0.0891 WER=0.1818 tags=-
- noisy: `mulk ko loot ky it hmarey taxes se yehe krsakty yai log ab ghareeb awam ko to taraqi deney se rhe..`
- gold:  `mulk ko loot ke yeh hamare taxes se yahi kar sakte yeh log ab ghareeb awam ko to taraqi dene se rahe.`
- pred:  `mulk ko loot ke it hamein taxes se yahi karsakti yeh log ab ghareeb awam ko to taraqi dene se rahe.`
- llm:   `mulk ko loot ke it hamein taxes se yahi karsakti yeh log ab ghareeb awam ko to taraqi denay se rahe.`

**sn-12759** char_edits=9 CER=0.0882 WER=0.2632 tags=-
- noisy: `plz mazoor lifz usi kar lia kry plz main byan sunte ho yai mazoor ky ilawa lafz takleef dyty....`
- gold:  `please mazoor lafz use kar liya kare please main bayan sunte ho yeh mazoor ke ilawa lafz takleef dete.`
- pred:  `please mazedar lifz usi kar liya kare please mein bayan sunte ho yeh mazedar ke ilawa lafz takleef dete.`
- llm:   `please mazedar leafs usi kar liya kare please mein bayan sunte ho yeh mazedar ke alawa lafz takleef dete.`

**sn-16718** char_edits=9 CER=0.0732 WER=0.2609 tags=-
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- pred:  `hakeem sahab allah tailaapko jazay khair de saalo se amal duay sunte hoon wazify parhte hoapki wazefor se faiz pahucha hai`
- llm:   `hakeem sahab allah tailaapko jaise khair de saalo se amal dui sunte hoon wazeefon parhte hoapki wazefor se faiz pahucha hai`

**sn-07869** char_edits=9 CER=0.0667 WER=0.1071 tags=-
- noisy: `tume ek insaan 6oa 6oa prny ka kahta raha tum cot order ke bat kartay rahy... to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- gold:  `tumhe ek insaan 6oa 6oa parhne ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- pred:  `tumhe ek insaan 6oa 6oa prny ka kehta raha tum coust order ke baat karte rahe. to bara order tha ya aate tum awam ko bewaqoof na samjho`
- llm:   `tum ek insaan 6oa 6oa pyare ka kehta raha tum coust order ke baat karte rahe. to bara order tha ya aate tum awam ko bewaqoof na samjho`

**sn-01725** char_edits=9 CER=0.0439 WER=0.1714 tags=-
- noisy: `murtasim needs to change his gatekeeper, wo didn't know malik zubair entered the house. wo wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- gold:  `murtasim needs to change his gatekeeper, who didn't know malik zubair entered the house. who wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- pred:  `murtasim needs to change his gatekeeper, woh didn't know mulk zubair entered the house. woh wasn't aware of marium escape. whohasnt inform murtasim that meerab hains left house alone. why is he there on gate`
- llm:   `murtasim needs to change his gatekeeper, woh didn't know mulk zubair entered the house. woh wasn't aware of marium escape. wah hasn't informed murtasim that meerab hains left house alone. why is he there on gate`

**sn-17339** char_edits=9 CER=0.1059 WER=0.125 tags=-
- noisy: `blochistan sobai assembly ke 43 memberas main se 38 ny apna haq e raidahi istaimal kya`
- gold:  `blochistan sobai assembly ke 43 members mein se 38 ne apna haq e raidahi istemal kiya`
- pred:  `boholistan sobai assembly ke 43 memar mein se 38 ne apna haq e raidahi istemal kiya`

**sn-02664** char_edits=9 CER=0.0978 WER=0.3333 tags=-
- noisy: `phir drmyan main mny sheesha rakh deya lanat reflect ho kappe chli gai#achasorrybye`
- gold:  `phir darmiyan mein main ne sheesha rakh diya lanat reflect ho kappe chali gayi #achasorrybye`
- pred:  `phir drmyan mein main ne sheesha rakh diya lanat reflect ho kapre chali gayi#ache sorrow bye`
- llm:   `phir drmyan mein mere sheesha rakh diya lanat reflect ho kapre chali gayi#ache sorrow bye`

**sn-24548** char_edits=9 CER=0.0938 WER=0.3684 tags=-
- noisy: `....main karta hun urdupoint walo sa baat ...tara be intero karh .tu be barha badmash bana huwa hai`
- gold:  `. main karta hoon urdupoint walo se baat. tera bhi intero karh. tu bhi bara badmash bana hua hai`
- pred:  `. main karta hoon urdupoint walo sa baat. tara be intero karo.tu be barha badmash bana hua hai`
- llm:   `. main karta hoon urdupoint walo sa baat. tara be intero karo.tu be badmaah badhana hua hai`

**sn-27416** char_edits=8 CER=0.129 WER=0.2308 tags=-
- noisy: `par is ki gair mojudgi tamam chezon ko be zaika bana deti hai`
- gold:  `par is ki gair mojudgi tamam cheezon ko be zaika bana deti hai`
- pred:  `har is ki gair maujoodgi tamam cheezon ko be zikka bana deti hai`
- llm:   `har is ki gair maujoodgi tamaam cheezon ko be zikka bana deti hai`

**sn-24865** char_edits=8 CER=0.1633 WER=0.4 tags=-
- noisy: `ya orat han e batmez or achi ni lag rahe`
- gold:  `yeh aurat hai hi badtameez aur achi nahi lag rahe`
- pred:  `ya aurat hain e batmez aur achi nahi lag rahe`

**sn-04145** char_edits=8 CER=0.1194 WER=0.3571 tags=-
- noisy: `na jani smajh he ni ata kyun yai apash me he ladte rahiti hai`
- gold:  `na jane samajh hi nahi aata kyun yeh aapas mein hi ladte rehte hain`
- pred:  `na jani samajh hi nahi aata kyun yeh apash mein hi laste rahiti hai`

**sn-15735** char_edits=8 CER=0.1509 WER=0.4167 tags=['dropped_words']
- noisy: `aus ko to hidayat agi magerapko abhi tak na ai`
- gold:  `us ko to hidayat aa gayi magar aapko abhi tak na aayi`
- pred:  `aus ko to hidayat aagi mageerapko abhi tak na aayi`

**sn-05790** char_edits=8 CER=0.0708 WER=0.25 tags=-
- noisy: `yai mulvi ni han jhony sins ka najayz beta han jo ke zina ko aam krwani ke leye nikah ko mushkil bana raha han`
- gold:  `yeh mulvi nahi hai jhony sins ka najayz beta hai jo ke zina ko aam karwane ke liye nikah ko mushkil bana raha hai`
- pred:  `yeh mulvi nahi hain jhone insa ka najayz beta hain jo ke zina ko aam krwani ke liye nikah ko mushkil bana raha hain`

## vs rules: 31 rows better, 98 rows worse, 168 equal

### Largest regressions vs rules (top 25)

**sn-05013** +11 char edits
- noisy: `makafat amal jasah karoh gah vasah bahroh gah`
- gold:  `makafat amal jasah karoh gah vasah bahroh gah`
- rules: `makafat amal jasah karoh gah vasah bahroh gah`
- hybrid: `mukafat amal jasa karoh gaah waseelah bahar gaah`

**sn-08966** +11 char edits
- noisy: `khattak was once defense minister, now gives press conference in his defence.`
- gold:  `khatak was once defense minister, now gives press conference in his defence.`
- rules: `khattak was once defense minister, now gives press conference in his defence.`
- hybrid: `khatkhak was once defense minister, now gais press conerssion in his defence.`

**sn-27416** +8 char edits
- noisy: `par is ki gair mojudgi tamam chezon ko be zaika bana deti hai`
- gold:  `par is ki gair mojudgi tamam cheezon ko be zaika bana deti hai`
- rules: `par is ki gair mojudgi tamam cheezon ko be zaika bana deti hai`
- hybrid: `har is ki gair maujoodgi tamam cheezon ko be zikka bana deti hai`

**sn-10104** +8 char edits
- noisy: `baba e mlolvi abdul haq ny urdu zaban ki asi khidmat anjam di jis ki missal dosri zaban ki tareekh main nahi milti`
- gold:  `baba e maulvi abdul haq ne urdu zaban ki aisi khidmat anjam di jis ki misaal doosri zaban ki tareekh mein nahi milti`
- rules: `baba e mlolvi abdul haq ne urdu zaban ki aisi khidmat anjam di jis ki misaal doosri zaban ki tareekh mein nahi milti`
- hybrid: `baba e maalowali abdul alhaq ne urdu zabaan ki aisi khidmaat anjam di jis ki misaal doosri zabaan ki tareekh mein nahi milti`

**sn-17339** +8 char edits
- noisy: `blochistan sobai assembly ke 43 memberas main se 38 ny apna haq e raidahi istaimal kya`
- gold:  `blochistan sobai assembly ke 43 members mein se 38 ne apna haq e raidahi istemal kiya`
- rules: `blochistan sobai assembly ke 43 memberas mein se 38 ne apna haq e raidahi istemal kiya`
- hybrid: `boholistan sobai assembly ke 43 memar mein se 38 ne apna haq e raidahi istemal kiya`

**sn-18778** +6 char edits
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- rules: `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 mein aasman jahangir ko lisl and leo eitinger prize mila.`
- hybrid: `2001 mein unhein aqwam e muttahida ke tariqiyat fund baraye khawateen ki taraf se millennium prize yaani ahazarey ke inaam aise nawaza gaya. 2002 mein aasman jahangir ko lasel and leo itinger prize mila.`

**sn-07869** +6 char edits
- noisy: `tume ek insaan 6oa 6oa prny ka kahta raha tum cot order ke bat kartay rahy... to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- gold:  `tumhe ek insaan 6oa 6oa parhne ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- rules: `tumhe ek insaan 6oa 6oa prny ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- hybrid: `tumhe ek insaan 6oa 6oa prny ka kehta raha tum coust order ke baat karte rahe. to bara order tha ya aate tum awam ko bewaqoof na samjho`

**sn-13840** +6 char edits
- noisy: `because ek baar ek banda baisan fry kar raha tha lekin wo pakk nahi rahe the to us ny gusse me kaha ky "pako re", waha se is ka naam "pakora" ho gya.`
- gold:  `because ek baar ek banda baisan fry kar raha tha lekin woh pak nahi rahe the to us ne gusse mein kaha ke " pako re ", wahan se is ka naam " pakora " ho gaya.`
- rules: `because ek baar ek banda baisan fry kar raha tha lekin woh pak nahi rahe the to us ne gusse mein kaha ke "pako re", wahan se is ka naam "pakora" ho gaya.`
- hybrid: `because ek baar ek bandah besan fry kar raha tha lekin woh pakn nahi rahe the to us ne gussa mein kaha ke "pakho re", wahan se is ka naam "pakora" ho gaya.`

**sn-06250** +6 char edits
- noisy: `tari bhen ko lun maro kesi d chock ki pedash. ghandy kahndan ki ulood. vp0 bando na tari ma ko choda phier to paida huwa`
- gold:  `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp 0 bando na tari maa ko choda phir to paida hua`
- rules: `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp0 bando na tari maa ko choda phier to paida hua`
- hybrid: `tari behen ko laun maro kaisi de chocki ki paedash. ghandy khandan ki ulood. vp0 bando na tari maa ko chuda pehier to paida hua`

**sn-17500** +6 char edits
- noisy: `hum peshawar kai log naturally allahhamdullilah pyaray hotai hai...`
- gold:  `hum peshawar ke log naturally alhamdulillah pyare hote hain.`
- rules: `hum peshawar kai log naturally allahhamdullilah pyare hoti hai.`
- hybrid: `hum peshawar kayi log naturally allahh almehdulah pyare hoti hai.`

**sn-00723** +6 char edits
- noisy: `lanti wazeroazam aapka buland ho.....iqbal i wish altaf hussain iske zehreeli pappy ek gaal per phir doosray gaal per.....phir dakhtay kis ka zahir kaam kerta.....plz dafa hojaeee pakistanapkey baap oa nhi.`
- gold:  `lanati wazeroazam aapka buland ho. iqbal i wish altaf hussain iske zehreeli pappy ek gaal par phir doosre gaal par. phir dekhte kis ka zahir kaam karta. please dafa ho jaye pakistan aapke baap oa nahi.`
- rules: `lanati wazeroazam aapka buland ho. iqbal i wish altaf hussain iske zehreeli pappy ek gaal par phir doosre gaal par. phir dekhte kis ka zahir kaam kerta. please dafa hojae pakistanapkey baap oa nahi.`
- hybrid: `lanati wazoar azam aapka buland ho. iqbal i wish altaf hussain iske zahreeli pappy ek gaal par phir doosre gaal par. phir dekhte kisi ka zaahir kaam kartaa. please dafa hojae pakistanapkey baap oa nahi.`

**sn-12847** +5 char edits
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- rules: `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- hybrid: `labbaik ya rasool allah. ke gilson nahi sirf pani pilaya gaya hai aur log goek dar goek allah talah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`

**sn-11164** +5 char edits
- noisy: `jo orat gair mard par apni zeenat zahir karni ke liye daman ghasite`
- gold:  `jo aurat gair mard par apni zeenat zahir karne ke liye daman ghasite`
- rules: `jo aurat gair mard par apni zeenat zahir karni ke liye daman ghasite`
- hybrid: `jo aurat gair mard par apni zeenat zaahir karni ke liye daman ghasit hai`

**sn-12759** +5 char edits
- noisy: `plz mazoor lifz usi kar lia kry plz main byan sunte ho yai mazoor ky ilawa lafz takleef dyty....`
- gold:  `please mazoor lafz use kar liya kare please main bayan sunte ho yeh mazoor ke ilawa lafz takleef dete.`
- rules: `please mazoor lifz usi kar liya kare please mein byan sunte ho yeh mazoor ke ilawa lafz takleef dete.`
- hybrid: `please mazedar lifz usi kar liya kare please mein bayan sunte ho yeh mazedar ke ilawa lafz takleef dete.`

**sn-01725** +5 char edits
- noisy: `murtasim needs to change his gatekeeper, wo didn't know malik zubair entered the house. wo wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- gold:  `murtasim needs to change his gatekeeper, who didn't know malik zubair entered the house. who wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- rules: `murtasim needs to change his gatekeeper, woh didn't know malik zubair entered the house. woh wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- hybrid: `murtasim needs to change his gatekeeper, woh didn't know mulk zubair entered the house. woh wasn't aware of marium escape. whohasnt inform murtasim that meerab hains left house alone. why is he there on gate`

**sn-02664** +5 char edits
- noisy: `phir drmyan main mny sheesha rakh deya lanat reflect ho kappe chli gai#achasorrybye`
- gold:  `phir darmiyan mein main ne sheesha rakh diya lanat reflect ho kappe chali gayi #achasorrybye`
- rules: `phir drmyan mein main ne sheesha rakh diya lanat reflect ho kappe chli gayi#achasorrybye`
- hybrid: `phir drmyan mein main ne sheesha rakh diya lanat reflect ho kapre chali gayi#ache sorrow bye`

**sn-00438** +4 char edits
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- rules: `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare gharesb se roti chen kaplogo ke peet nahi bhrty sharum karo`
- hybrid: `allah pak tum ko aur jis jis ne sath diya sab ko jahnmay dar kare gharesib se roti chain kaplogon ke peeete nahi bhartee sharum karo`

**sn-14715** +4 char edits
- noisy: `humen to sirf aapse mulakat karni hai`
- gold:  `hamein to sirf aap se mulakat karni hai`
- rules: `hamein to sirf aap se mulakat karni hai`
- hybrid: `hamein to sirf aap se mulk karna hai`

**sn-17960** +4 char edits
- noisy: `halal kae paisay hoti to nahi deta koe taj. haram kae paisay hi hongae`
- gold:  `halal ke paise hote to nahi deta koi taj. haram ke paise hi honge`
- rules: `halal ke paise hoti to nahi deta koi taj. haram ke paise hi hongae`
- hybrid: `halal ke paise hoti to nahi deta koi taj. harmi ke paise hi ho gaye`

**sn-27211** +4 char edits
- noisy: `sudhar ki jarurat nahin hai bahut jyada sudhar ki jarurat hai ab chunav vahi ladna chahie jo bilkul ekadam saaf ho`
- gold:  `sudhar ki zaroorat nahi hai bohat zyada sudhar ki zaroorat hai ab chunav wahi ladna chahiye jo bilkul ekadam saaf ho`
- rules: `sudhar ki zaroorat nahi hai bohat zyada sudhar ki zaroorat hai ab chunav vahi ladna chahiye jo bilkul ekadam saaf ho`
- hybrid: `sudhar ki zaroorat nahi hai bohat zyada sudhar ki zaroorat hai ab chunav vahi larana chahiye jo bilkul aikadam saaf ho`

**sn-01819** +3 char edits
- noisy: `main jodhpur jar aha hon, tumhe mare aehl-o-ayaal ko saath li kar forum hindustan highway commision chale ao or waha panah li lo`
- gold:  `main jodhpur ja raha hoon, tumhein mere aehl-o-ayaal ko sath le kar forum hindustan highway commision chale aao aur wahan panah le lo`
- rules: `main jodhpur jar aha hoon, tumhein mere aehl-o-ayaal ko sath li kar forum hindustan highway commision chale aao aur wahan panah li lo`
- hybrid: `main jodhpur jar acha hoon, tumhein mere aehl-o-ayaal ko sath li kar forum hindustani highway commission chale aao aur wahan panah li lo`

**sn-10130** +3 char edits
- noisy: `sab chori ka pasa. gandu ny lagya hamaray mulk ka paisy in bc ki ayashiyooo ma gaya han sara`
- gold:  `sab chori ka paisa. gandu ne lagaya hamare mulk ka paise in bc ki ayashiyo mein gaya hai saara`
- rules: `sab chori ka pasa. gandu ne lagaya hamare mulk ka paise in bc ki ayashiyo mein gaya hain saara`
- hybrid: `sab chori ka pasa. gandu ne lagaya hamare mulk ka paise in bc ki aishiyao mein gaya hain saara`

**sn-25397** +3 char edits
- noisy: `tum log bc luttairy saath thay lotty zaleel log`
- gold:  `tum log bc lutere sath the lotty zaleel log`
- rules: `tum log bc luttairy sath the lotty zaleel log`
- hybrid: `tum log bc luttairy sath the loote zaleel log`

**sn-01405** +3 char edits
- noisy: `alami satah par is film ny 135 arab bharti rupay (taqreban 21 million american dollar) ka business kya`
- gold:  `aalmi satah par is film ne 135 arab bharti rupay (taqreban 21 million american dollar) ka business kiya`
- rules: `aalmi satah par is film ne 135 arab bharti rupay (taqreban 21 million american dollar) ka business kiya`
- hybrid: `aalmi satah par is film ne 135 arab bharty rupay (taqreban 21 million americi dollar) ka business kiya`

**sn-20772** +3 char edits
- noisy: `erdugan be like___es bhadway ko main ny kab bulaya`
- gold:  `erdugan be like is bhadway ko main ne kab bulaya`
- rules: `erdugan be like___is bhadway ko main ne kab bulaya`
- hybrid: `erdugan be like___is bhadve ko main ne kab bulaya`
