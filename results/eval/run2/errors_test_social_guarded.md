# Errors: test_social / guarded

- rows: 297 · CER 0.0528 · WER 0.1676
- rows with any word error: 216
- share of all char edits from the worst 10 rows: **17.9%**; from the worst 10% (29 rows): **39.3%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 6 | 4.0% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 145 | 138 | 4 | 3 | 0 |
| over_corrected | 225 | 221 | 2 | 0 | 2 |
| wrong_fix | 176 | 169 | 5 | 2 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `karni` → gold `karne` / pred `karni`
- 5× `kya` → gold `kiya` / pred `kya`
- 3× `liya` → gold `liye` / pred `liya`
- 3× `hai` → gold `hain` / pred `hai`
- 2× `labaik` → gold `labbaik` / pred `labaik`
- 2× `honi` → gold `hone` / pred `honi`
- 2× `li` → gold `le` / pred `li`
- 2× `usi` → gold `use` / pred `usi`
- 2× `sa` → gold `se` / pred `sa`
- 2× `ya` → gold `yeh` / pred `ya`
- 2× `jhum` → gold `jhoom` / pred `jhum`
- 2× `lagte` → gold `lagti` / pred `lagte`
- 2× `kaam` → gold `kam` / pred `kaam`
- 1× `husin` → gold `husn` / pred `husin`
- 1× `nawajy` → gold `nawaz` / pred `nawajy`
- 1× `gulaamo` → gold `ghulamo` / pred `gulaamo`
- 1× `labi` → gold `lambi` / pred `labi`
- 1× `kaha` → gold `kahan` / pred `kaha`
- 1× `andy` → gold `ande` / pred `andy`
- 1× `c` → gold `si` / pred `c`
- 1× `hain` → gold `hai` / pred `hain`
- 1× `dekha` → gold `dikha` / pred `dekha`
- 1× `mall` → gold `maal` / pred `mall`
- 1× `miltaa` → gold `milta` / pred `miltaa`
- 1× `chahiyah` → gold `chahiye` / pred `chahiyah`

### Top over_corrected (noisy → gold / pred)

- 7× `main` → gold `main` / pred `mein`
- 3× `zahir` → gold `zahir` / pred `zaahir`
- 3× `anjam` → gold `anjam` / pred `anjaam`
- 3× `ki` → gold `ki` / pred `ke`
- 3× `wale` → gold `wale` / pred `waale`
- 3× `bhi` → gold `bhi` / pred `bhai`
- 2× `yani` → gold `yani` / pred `yaani`
- 2× `ke` → gold `ke` / pred `ka`
- 2× `the` → gold `the` / pred `thay`
- 2× `ilawa` → gold `ilawa` / pred `alawa`
- 2× `ja` → gold `ja` / pred `jao`
- 2× `par` → gold `par` / pred `har`
- 2× `tamam` → gold `tamam` / pred `tamaam`
- 2× `faiz` → gold `faiz` / pred `faz`
- 2× `lazmi` → gold `lazmi` / pred `lazim`
- 2× `dono` → gold `dono` / pred `donon`
- 2× `zaban` → gold `zaban` / pred `zabaan`
- 2× `gah` → gold `gah` / pred `gaah`
- 2× `hua` → gold `hua` / pred `ho`
- 2× `mazoor` → gold `mazoor` / pred `mazedar`
- 2× `gaal` → gold `gaal` / pred `gale`
- 1× `ouff` → gold `ouff` / pred `uff`
- 1× `kaccha` → gold `kaccha` / pred `kachha`
- 1× `haraam` → gold `haraam` / pred `haram`
- 1× `tarqiati` → gold `tarqiati` / pred `tariqiyat`

### Top wrong_fix (noisy → gold / pred)

- 17× `han` → gold `hai` / pred `hain`
- 3× `intne` → gold `itni` / pred `itne`
- 2× `thay` → gold `they` / pred `the`
- 2× `gouk` → gold `jouq` / pred `goek`
- 2× `oqaat` → gold `auqaat` / pred `auqat`
- 2× `alami` → gold `aalmi` / pred `aalami`
- 2× `tume` → gold `tumhe` / pred `tum`
- 2× `hoo` → gold `ho` / pred `hoon`
- 2× `wo` → gold `who` / pred `woh`
- 2× `ma` → gold `maa` / pred `mein`
- 1× `begaerit` → gold `begairat` / pred `begairit`
- 1× `ma ny` → gold `main` / pred `mein`
- 1× `unhay` → gold `unhein` / pred `unhain`
- 1× `khawateeen` → gold `khawateen` / pred `khwateen`
- 1× `ase` → gold `ise` / pred `aise`
- 1× `asman` → gold `asma` / pred `aasman`
- 1× `nain` → gold `mein` / pred `nahi`
- 1× `gata` → gold `jata` / pred `gaya`
- 1× `tallah` → gold `taala` / pred `talah`
- 1× `hyapko` → gold `aapko` / pred `apko`
- 1× `daikha` → gold `dikha` / pred `dekha`
- 1× `dekhaoo` → gold `dikhao` / pred `dekho`
- 1× `karsatke` → gold `kar sakte` / pred `karastake`
- 1× `jodhpur jar` → gold `jodhpur ja` / pred `jodhpur`
- 1× `aha` → gold `raha` / pred `zaroor acha`

## Worst 25 rows (by char edits)

**sn-08966** char_edits=27 CER=0.3553 WER=0.4167 tags=- guard=ok
- noisy: `khattak was once defense minister, now gives press conference in his defence.`
- gold:  `khatak was once defense minister, now gives press conference in his defence.`
- pred:  `khatkhak was once daanveen minister, now gais press conerssion in his daanvein.`

**sn-01819** char_edits=20 CER=0.1504 WER=0.3478 tags=- guard=ok
- noisy: `main jodhpur jar aha hon, tumhe mare aehl-o-ayaal ko saath li kar forum hindustan highway commision chale ao or waha panah li lo`
- gold:  `main jodhpur ja raha hoon, tumhein mere aehl-o-ayaal ko sath le kar forum hindustan highway commision chale aao aur wahan panah le lo`
- pred:  `mein jodhpur zaroor acha hoon, tumhein mere ahle-waalii ko sath li kar forum hindustani highway commission chale aao aur wahan panah li lo`

**sn-00438** char_edits=18 CER=0.1374 WER=0.3571 tags=- guard=ok
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- pred:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnmay dar karein gharesib se roti chain kaplogon ke peeete nahi bhartee sharum karo`

**sn-16718** char_edits=18 CER=0.1463 WER=0.3913 tags=- guard=ok
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- pred:  `hakeem sahab allah tailaapko jaise khair de saalo se amal dui sunte hoon wazeefon parhte hoapki wazefor se faiz pahucha hai`

**sn-24548** char_edits=17 CER=0.1771 WER=0.4737 tags=- guard=ok
- noisy: `....main karta hun urdupoint walo sa baat ...tara be intero karh .tu be barha badmash bana huwa hai`
- gold:  `. main karta hoon urdupoint walo se baat. tera bhi intero karh. tu bhi bara badmash bana hua hai`
- pred:  `. main karta hoon urdupoint walo sa baat. tara be intero karo.tu be badmaah badhana hua hai`

**sn-12847** char_edits=16 CER=0.1026 WER=0.2333 tags=- guard=ok
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- pred:  `labaik ya rasool allah. ke gilson nahi sirf pani pilaya gaya hai aur log goek dar goek allah talah ki raza ki khatir aa rahe hain. labaik ya rasool allah.`

**sn-18778** char_edits=15 CER=0.0761 WER=0.2941 tags=- guard=ok
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- pred:  `2001 mein unhain aqwam e muttahida ke tariqiyat fund baraye khwateen ki taraf se millennium prize yaani ahazarey ke inaam aise nawaza gaya. 2002 mein aasman jahangir ko lasel and lion itinger prize mila.`

**sn-06250** char_edits=15 CER=0.123 WER=0.3846 tags=- guard=ok
- noisy: `tari bhen ko lun maro kesi d chock ki pedash. ghandy kahndan ki ulood. vp0 bando na tari ma ko choda phier to paida huwa`
- gold:  `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp 0 bando na tari maa ko choda phir to paida hua`
- pred:  `tari behen ko laun maro kaisi de chocki ki paedash. ghandy mandhan ki ulood. wp0 bando na tari mein ko chuda pehier to paida hua`

**sn-17500** char_edits=15 CER=0.25 WER=0.5556 tags=- guard=ok
- noisy: `hum peshawar kai log naturally allahhamdullilah pyaray hotai hai...`
- gold:  `hum peshawar ke log naturally alhamdulillah pyare hote hain.`
- pred:  `hum peshawar kayi log naturally allahh almehdulah pyare hoti hai.`

**sn-01725** char_edits=14 CER=0.0683 WER=0.2571 tags=- guard=ok
- noisy: `murtasim needs to change his gatekeeper, wo didn't know malik zubair entered the house. wo wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- gold:  `murtasim needs to change his gatekeeper, who didn't know malik zubair entered the house. who wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- pred:  `murtasim needs to change his gatekeeper, woh didn't know mulk zubair entered the house. woh wasn't aware of marium escape. wah hasn't informed murtasim that meerab hains left house alone. why is he there on gate`

**sn-02003** char_edits=14 CER=0.0933 WER=0.2903 tags=- guard=ok
- noisy: `drame . koe yai to pauchay in sy k. intne nafrat hoo kyu rahe hai army sy logo ko .. dramay bazi hai.. shahedon ka naam laga kar apni sisasat kar rahay hain`
- gold:  `drame. koi yeh to poochhe in se ke. itni nafrat ho kyun rahi hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni siyasat kar rahe hain`
- pred:  `drame. koi yeh to pachchein se ke. itne nafrat hoon kyunki rahe hai army se logo ko. drame baazi hai. shahidon ka naam laga kar apni sisaat kar rahe hain`

**sn-02664** char_edits=14 CER=0.1522 WER=0.4667 tags=- guard=ok
- noisy: `phir drmyan main mny sheesha rakh deya lanat reflect ho kappe chli gai#achasorrybye`
- gold:  `phir darmiyan mein main ne sheesha rakh diya lanat reflect ho kappe chali gayi #achasorrybye`
- pred:  `phir drmyan mein mere sheesha rakh diya lanat reflect ho kapre chali gayi#ache sorrow bye`

**sn-00723** char_edits=14 CER=0.0697 WER=0.3056 tags=- guard=ok
- noisy: `lanti wazeroazam aapka buland ho.....iqbal i wish altaf hussain iske zehreeli pappy ek gaal per phir doosray gaal per.....phir dakhtay kis ka zahir kaam kerta.....plz dafa hojaeee pakistanapkey baap oa nhi.`
- gold:  `lanati wazeroazam aapka buland ho. iqbal i wish altaf hussain iske zehreeli pappy ek gaal par phir doosre gaal par. phir dekhte kis ka zahir kaam karta. please dafa ho jaye pakistan aapke baap oa nahi.`
- pred:  `lanati wazoar azam aapka buland ho. iqbal i wish altaf hussain iske zahreeli pappy ek gale par phir doosre gale par. phir dekhte kisi ka zaahir kaam kartaa. please dafa ho jaye pakistan apki baapoa nahi.`

**sn-10104** char_edits=13 CER=0.1121 WER=0.3478 tags=- guard=ok
- noisy: `baba e mlolvi abdul haq ny urdu zaban ki asi khidmat anjam di jis ki missal dosri zaban ki tareekh main nahi milti`
- gold:  `baba e maulvi abdul haq ne urdu zaban ki aisi khidmat anjam di jis ki misaal doosri zaban ki tareekh mein nahi milti`
- pred:  `baba e maalowali abdul alhaq ne urdu zabaan ki aisi khidmaat anjaam di jis ke missal doosri zabaan ki tareekh mein nahi milti`

**sn-17006** char_edits=12 CER=0.0784 WER=0.2414 tags=- guard=ok
- noisy: `asman se gira khajoor ma. atka.. doodh ka doodh pani ka pani... dane dane par likha han khanay wale ka naam... thali. ka. baingan.... daal. ma. kuch kala han`
- gold:  `aasman se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hai khane wale ka naam. thali. ka. baingan. daal. mein. kuch kala hai`
- pred:  `aisa samne se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hain khandae waale ka naam. thali. ka. baingan. daal. main. kuch kala hain`

**sn-03212** char_edits=12 CER=0.0828 WER=0.1786 tags=- guard=ok
- noisy: `tum kis school main prty rhy ho gando tmy bolny ka nahi pata chalta likha huwa b nahi par skty tum pakistan ko kya smbhalo gy gandy andy`
- gold:  `tum kis school mein parhte rahe ho gando tumhe bolne ka nahi pata chalta likha hua bhi nahi parh sakte tum pakistan ko kya sambhalo ge gande andy`
- pred:  `tum kis school mein pyar rahe ho gando tum mat bolne ka nahi pata chalta likha hua bhi nahi par sakte tum pakistan ko kya samjho ge gande andy`

**sn-16092** char_edits=11 CER=0.0663 WER=0.2121 tags=- guard=ok
- noisy: `allah ka shukar hai hum india main allah kaay pas jakar itna too zaroor jawab daay sakeyngay ki hum hindu hukmarani main thay per hamari aurto naay yai galeech pan nahi kiya.....`
- gold:  `allah ka shukar hai hum india mein allah ke pas ja kar itna to zaroor jawab de sakenge ki hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kiya.`
- pred:  `allah ka shukar hai hum india mein allah ke paas ja kar itna to zaroor jawaab daise ke sakinge ki hum hindu hukmarani mein the par hamari auraton ne yeh galeech pana nahi kiya.`

**sn-05369** char_edits=11 CER=0.1089 WER=0.2273 tags=- guard=ok
- noisy: `mulk ko loot ky it hmarey taxes se yehe krsakty yai log ab ghareeb awam ko to taraqi deney se rhe..`
- gold:  `mulk ko loot ke yeh hamare taxes se yahi kar sakte yeh log ab ghareeb awam ko to taraqi dene se rahe.`
- pred:  `mulk ko loot ke it hamein taxes se yahi karsakti yeh log ab ghareeb awam ko to taraqi denay se rahe.`

**sn-05013** char_edits=11 CER=0.2444 WER=0.75 tags=- guard=ok
- noisy: `makafat amal jasah karoh gah vasah bahroh gah`
- gold:  `makafat amal jasah karoh gah vasah bahroh gah`
- pred:  `mukafat amal jasa karoh gaah waseelah bahar gaah`

**sn-12759** char_edits=11 CER=0.1078 WER=0.3158 tags=- guard=ok
- noisy: `plz mazoor lifz usi kar lia kry plz main byan sunte ho yai mazoor ky ilawa lafz takleef dyty....`
- gold:  `please mazoor lafz use kar liya kare please main bayan sunte ho yeh mazoor ke ilawa lafz takleef dete.`
- pred:  `please mazedar leafs usi kar liya kare please mein bayan sunte ho yeh mazedar ke alawa lafz takleef dete.`

**sn-07869** char_edits=11 CER=0.0815 WER=0.1429 tags=- guard=ok
- noisy: `tume ek insaan 6oa 6oa prny ka kahta raha tum cot order ke bat kartay rahy... to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- gold:  `tumhe ek insaan 6oa 6oa parhne ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- pred:  `tum ek insaan 6oa 6oa pyare ka kehta raha tum coust order ke baat karte rahe. to bara order tha ya aate tum awam ko bewaqoof na samjho`

**sn-03095** char_edits=11 CER=0.44 WER=1.2 tags=- guard=ok
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- pred:  `main ne jhum mane jhum jhum`

**sn-03346** char_edits=10 CER=0.1282 WER=0.2941 tags=- guard=ok
- noisy: `shukar hai aqal der se ai par ai to sahe. and rana sab we always love you.`
- gold:  `shukar hai aqal der se aayi par aayi to sahi. and rana sab we always love you.`
- pred:  `shukar hai aqal der se aye par aaye to shao. and rana sab waa always loo you.`

**sn-27416** char_edits=9 CER=0.1452 WER=0.3077 tags=- guard=ok
- noisy: `par is ki gair mojudgi tamam chezon ko be zaika bana deti hai`
- gold:  `par is ki gair mojudgi tamam cheezon ko be zaika bana deti hai`
- pred:  `har is ki gair maujoodgi tamaam cheezon ko be zikka bana deti hai`

**sn-25397** char_edits=9 CER=0.2093 WER=0.3333 tags=- guard=ok
- noisy: `tum log bc luttairy saath thay lotty zaleel log`
- gold:  `tum log bc lutere sath the lotty zaleel log`
- pred:  `tum log bc luttairy sath the loote zalal log`

## vs rules: 29 rows better, 142 rows worse, 126 equal

### Largest regressions vs rules (top 25)

**sn-08966** +26 char edits
- noisy: `khattak was once defense minister, now gives press conference in his defence.`
- gold:  `khatak was once defense minister, now gives press conference in his defence.`
- rules: `khattak was once defense minister, now gives press conference in his defence.`
- guarded: `khatkhak was once daanveen minister, now gais press conerssion in his daanvein.`

**sn-01819** +16 char edits
- noisy: `main jodhpur jar aha hon, tumhe mare aehl-o-ayaal ko saath li kar forum hindustan highway commision chale ao or waha panah li lo`
- gold:  `main jodhpur ja raha hoon, tumhein mere aehl-o-ayaal ko sath le kar forum hindustan highway commision chale aao aur wahan panah le lo`
- rules: `main jodhpur jar aha hoon, tumhein mere aehl-o-ayaal ko sath li kar forum hindustan highway commision chale aao aur wahan panah li lo`
- guarded: `mein jodhpur zaroor acha hoon, tumhein mere ahle-waalii ko sath li kar forum hindustani highway commission chale aao aur wahan panah li lo`

**sn-06250** +13 char edits
- noisy: `tari bhen ko lun maro kesi d chock ki pedash. ghandy kahndan ki ulood. vp0 bando na tari ma ko choda phier to paida huwa`
- gold:  `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp 0 bando na tari maa ko choda phir to paida hua`
- rules: `tari behen ko lun maro kaisi d chock ki pedash. ghandy khandan ki ulood. vp0 bando na tari maa ko choda phier to paida hua`
- guarded: `tari behen ko laun maro kaisi de chocki ki paedash. ghandy mandhan ki ulood. wp0 bando na tari mein ko chuda pehier to paida hua`

**sn-10104** +11 char edits
- noisy: `baba e mlolvi abdul haq ny urdu zaban ki asi khidmat anjam di jis ki missal dosri zaban ki tareekh main nahi milti`
- gold:  `baba e maulvi abdul haq ne urdu zaban ki aisi khidmat anjam di jis ki misaal doosri zaban ki tareekh mein nahi milti`
- rules: `baba e mlolvi abdul haq ne urdu zaban ki aisi khidmat anjam di jis ki misaal doosri zaban ki tareekh mein nahi milti`
- guarded: `baba e maalowali abdul alhaq ne urdu zabaan ki aisi khidmaat anjaam di jis ke missal doosri zabaan ki tareekh mein nahi milti`

**sn-05013** +11 char edits
- noisy: `makafat amal jasah karoh gah vasah bahroh gah`
- gold:  `makafat amal jasah karoh gah vasah bahroh gah`
- rules: `makafat amal jasah karoh gah vasah bahroh gah`
- guarded: `mukafat amal jasa karoh gaah waseelah bahar gaah`

**sn-18778** +10 char edits
- noisy: `2001 main unhay aqwam e muttahida ke tarqiati fund barae khawateeen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 main asman jahangir ko lisl and leo eitinger prize mila.`
- gold:  `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ise nawaza gaya. 2002 mein asma jahangir ko lisl and leo eitinger prize mila.`
- rules: `2001 mein unhein aqwam e muttahida ke tarqiati fund barae khawateen ki taraf se millennium prize yani ahazarey ke inaam ase nawaza gea. 2002 mein aasman jahangir ko lisl and leo eitinger prize mila.`
- guarded: `2001 mein unhain aqwam e muttahida ke tariqiyat fund baraye khwateen ki taraf se millennium prize yaani ahazarey ke inaam aise nawaza gaya. 2002 mein aasman jahangir ko lasel and lion itinger prize mila.`

**sn-16718** +10 char edits
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- rules: `hakeem sahab allah tallaapko jazay khair de saalo se amal duay sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`
- guarded: `hakeem sahab allah tailaapko jaise khair de saalo se amal dui sunte hoon wazeefon parhte hoapki wazefor se faiz pahucha hai`

**sn-01725** +10 char edits
- noisy: `murtasim needs to change his gatekeeper, wo didn't know malik zubair entered the house. wo wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- gold:  `murtasim needs to change his gatekeeper, who didn't know malik zubair entered the house. who wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- rules: `murtasim needs to change his gatekeeper, woh didn't know malik zubair entered the house. woh wasnt aware of marium escape. whohasnt inform murtasim that meerab hans left house alon. why is he there on gate`
- guarded: `murtasim needs to change his gatekeeper, woh didn't know mulk zubair entered the house. woh wasn't aware of marium escape. wah hasn't informed murtasim that meerab hains left house alone. why is he there on gate`

**sn-02664** +10 char edits
- noisy: `phir drmyan main mny sheesha rakh deya lanat reflect ho kappe chli gai#achasorrybye`
- gold:  `phir darmiyan mein main ne sheesha rakh diya lanat reflect ho kappe chali gayi #achasorrybye`
- rules: `phir drmyan mein main ne sheesha rakh diya lanat reflect ho kappe chli gayi#achasorrybye`
- guarded: `phir drmyan mein mere sheesha rakh diya lanat reflect ho kapre chali gayi#ache sorrow bye`

**sn-27416** +9 char edits
- noisy: `par is ki gair mojudgi tamam chezon ko be zaika bana deti hai`
- gold:  `par is ki gair mojudgi tamam cheezon ko be zaika bana deti hai`
- rules: `par is ki gair mojudgi tamam cheezon ko be zaika bana deti hai`
- guarded: `har is ki gair maujoodgi tamaam cheezon ko be zikka bana deti hai`

**sn-17006** +9 char edits
- noisy: `asman se gira khajoor ma. atka.. doodh ka doodh pani ka pani... dane dane par likha han khanay wale ka naam... thali. ka. baingan.... daal. ma. kuch kala han`
- gold:  `aasman se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hai khane wale ka naam. thali. ka. baingan. daal. mein. kuch kala hai`
- rules: `aasman se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hain khane wale ka naam. thali. ka. baingan. daal. main. kuch kala hain`
- guarded: `aisa samne se gira khajoor mein. atka. doodh ka doodh pani ka pani. dane dane par likha hain khandae waale ka naam. thali. ka. baingan. daal. main. kuch kala hain`

**sn-24548** +9 char edits
- noisy: `....main karta hun urdupoint walo sa baat ...tara be intero karh .tu be barha badmash bana huwa hai`
- gold:  `. main karta hoon urdupoint walo se baat. tera bhi intero karh. tu bhi bara badmash bana hua hai`
- rules: `. main karta hoon urdupoint walo sa baat. tara be intero karh.tu be barha badmash bana hua hai`
- guarded: `. main karta hoon urdupoint walo sa baat. tara be intero karo.tu be badmaah badhana hua hai`

**sn-07869** +8 char edits
- noisy: `tume ek insaan 6oa 6oa prny ka kahta raha tum cot order ke bat kartay rahy... to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- gold:  `tumhe ek insaan 6oa 6oa parhne ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- rules: `tumhe ek insaan 6oa 6oa prny ka kehta raha tum cot order ke baat karte rahe. to bara order tha ya aeen tum awam ko bewaqoof na samjho`
- guarded: `tum ek insaan 6oa 6oa pyare ka kehta raha tum coust order ke baat karte rahe. to bara order tha ya aate tum awam ko bewaqoof na samjho`

**sn-17339** +8 char edits
- noisy: `blochistan sobai assembly ke 43 memberas main se 38 ny apna haq e raidahi istaimal kya`
- gold:  `blochistan sobai assembly ke 43 members mein se 38 ne apna haq e raidahi istemal kiya`
- rules: `blochistan sobai assembly ke 43 memberas mein se 38 ne apna haq e raidahi istemal kiya`
- guarded: `boholistan sobai assembly ke 43 memar mein se 38 ne apna haq e raidahi istemal kiya`

**sn-00723** +8 char edits
- noisy: `lanti wazeroazam aapka buland ho.....iqbal i wish altaf hussain iske zehreeli pappy ek gaal per phir doosray gaal per.....phir dakhtay kis ka zahir kaam kerta.....plz dafa hojaeee pakistanapkey baap oa nhi.`
- gold:  `lanati wazeroazam aapka buland ho. iqbal i wish altaf hussain iske zehreeli pappy ek gaal par phir doosre gaal par. phir dekhte kis ka zahir kaam karta. please dafa ho jaye pakistan aapke baap oa nahi.`
- rules: `lanati wazeroazam aapka buland ho. iqbal i wish altaf hussain iske zehreeli pappy ek gaal par phir doosre gaal par. phir dekhte kis ka zahir kaam kerta. please dafa hojae pakistanapkey baap oa nahi.`
- guarded: `lanati wazoar azam aapka buland ho. iqbal i wish altaf hussain iske zahreeli pappy ek gale par phir doosre gale par. phir dekhte kisi ka zaahir kaam kartaa. please dafa ho jaye pakistan apki baapoa nahi.`

**sn-12847** +7 char edits
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- rules: `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- guarded: `labaik ya rasool allah. ke gilson nahi sirf pani pilaya gaya hai aur log goek dar goek allah talah ki raza ki khatir aa rahe hain. labaik ya rasool allah.`

**sn-16092** +7 char edits
- noisy: `allah ka shukar hai hum india main allah kaay pas jakar itna too zaroor jawab daay sakeyngay ki hum hindu hukmarani main thay per hamari aurto naay yai galeech pan nahi kiya.....`
- gold:  `allah ka shukar hai hum india mein allah ke pas ja kar itna to zaroor jawab de sakenge ki hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kiya.`
- rules: `allah ka shukar hai hum india mein allah ke pas ja kar itna to zaroor jawab de sakeyngay ki hum hindu hukmarani mein the par hamari aurton ne yeh galeech pan nahi kya.`
- guarded: `allah ka shukar hai hum india mein allah ke paas ja kar itna to zaroor jawaab daise ke sakinge ki hum hindu hukmarani mein the par hamari auraton ne yeh galeech pana nahi kiya.`

**sn-12759** +7 char edits
- noisy: `plz mazoor lifz usi kar lia kry plz main byan sunte ho yai mazoor ky ilawa lafz takleef dyty....`
- gold:  `please mazoor lafz use kar liya kare please main bayan sunte ho yeh mazoor ke ilawa lafz takleef dete.`
- rules: `please mazoor lifz usi kar liya kare please mein byan sunte ho yeh mazoor ke ilawa lafz takleef dete.`
- guarded: `please mazedar leafs usi kar liya kare please mein bayan sunte ho yeh mazedar ke alawa lafz takleef dete.`

**sn-03212** +7 char edits
- noisy: `tum kis school main prty rhy ho gando tmy bolny ka nahi pata chalta likha huwa b nahi par skty tum pakistan ko kya smbhalo gy gandy andy`
- gold:  `tum kis school mein parhte rahe ho gando tumhe bolne ka nahi pata chalta likha hua bhi nahi parh sakte tum pakistan ko kya sambhalo ge gande andy`
- rules: `tum kis school mein prty rahe ho gando tumhe bolne ka nahi pata chalta likha hua bhi nahi par sakte tum pakistan ko kya smbhalo ge gande andy`
- guarded: `tum kis school mein pyar rahe ho gando tum mat bolne ka nahi pata chalta likha hua bhi nahi par sakte tum pakistan ko kya samjho ge gande andy`

**sn-17132** +7 char edits
- noisy: `vn000 hazar fi bandi isly aa rhy hai yai log`
- gold:  `vn 000 hazaar fi bandi is liye aa rahe hai yeh log`
- rules: `vn000 hazaar fi bandi is liye aa rahe hai yeh log`
- guarded: `van000 hazaar bhi bandi ise aa rahe hai yeh log`

**sn-14267** +7 char edits
- noisy: `mir ghazanfar ali khan ny governor gilgit ky uhday ka halaf utha lia wazeer e azam ki amad per sarkein band schools ky parchay mutasir`
- gold:  `mir ghazanfar ali khan ne governor gilgit ke uhday ka halaf utha liya wazeer e azam ki amad par sarkein band schools ke parche mutasir`
- rules: `mir ghazanfar ali khan ne governor gilgit ke uhday ka halaf utha liya wazeer e azam ki amad par sarkein band schools ke parchay mutasir`
- guarded: `mir ghazanfar ali khan ne governor gilgit ke ahade ka halaf utha liya wazeer e azam ki aamad par sarkein bin schools ke parchay mutasir`

**sn-24786** +6 char edits
- noisy: `bhai mare yahan ke pm ko 10 saal honi wale hai. mare dp dhyan se daikh`
- gold:  `bhai mere yahan ke pm ko 10 saal hone wale hai. mere dp dhyan se dekh`
- rules: `bhai mere yahan ke pm ko 10 saal honi wale hai. mere dp dhyan se dekh`
- guarded: `bhai mere yahan ka pm ko 10 saal honi wale hai. mere dopahar dhyan se dekh`

**sn-00438** +6 char edits
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- rules: `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare gharesb se roti chen kaplogo ke peet nahi bhrty sharum karo`
- guarded: `allah pak tum ko aur jis jis ne sath diya sab ko jahnmay dar karein gharesib se roti chain kaplogon ke peeete nahi bhartee sharum karo`

**sn-20772** +6 char edits
- noisy: `erdugan be like___es bhadway ko main ny kab bulaya`
- gold:  `erdugan be like is bhadway ko main ne kab bulaya`
- rules: `erdugan be like___is bhadway ko main ne kab bulaya`
- guarded: `erdugan be like ___ es bhadve ko mein ne kab bulaya`

**sn-09669** +6 char edits
- noisy: `un tamam awamil nay zulfiqar ali bhutto ky saisi soch ky khadokhal tashkeel deye tha.`
- gold:  `un tamam awamil ne zulfiqar ali bhutto ke saisi soch ke khadokhal tashkeel diye tha.`
- rules: `un tamam awamil ne zulfiqar ali bhutto ke saisi soch ke khadokhal tashkeel diye tha.`
- guarded: `un tamaam awamil ne zulfiqar ali bhutto ke siyasi soch ke khaadukhal tashkeel diye tha.`
