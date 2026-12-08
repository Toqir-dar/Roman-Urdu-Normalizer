# Errors: test_social_uci / guarded

- rows: 186 · CER 0.0657 · WER 0.2151
- rows with any word error: 152
- share of all char edits from the worst 10 rows: **18.1%**; from the worst 10% (18 rows): **29.2%**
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
| missed | 135 | 123 | 11 | 1 | 0 |
| over_corrected | 60 | 37 | 5 | 18 | 0 |
| wrong_fix | 139 | 136 | 2 | 1 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 4× `kiya` → gold `kya` / pred `kiya`
- 3× `app` → gold `aap` / pred `app`
- 2× `sadgi` → gold `saadgi` / pred `sadgi`
- 2× `ek` → gold `aik` / pred `ek`
- 2× `a` → gold `aa` / pred `a`
- 2× `tulba` → gold `talba` / pred `tulba`
- 2× `aor` → gold `aur` / pred `aor`
- 2× `bus` → gold `bas` / pred `bus`
- 2× `masha allah` → gold `mashallah` / pred `masha allah`
- 2× `lanat` → gold `laanat` / pred `lanat`
- 2× `main` → gold `mein` / pred `main`
- 1× `akhri` → gold `aakhri` / pred `akhri`
- 1× `ashray` → gold `ashre` / pred `ashray`
- 1× `barishon` → gold `baarishon` / pred `barishon`
- 1× `baldyati` → gold `baldiyati` / pred `baldyati`
- 1× `karengy` → gold `karenge` / pred `karengy`
- 1× `salahiyaton` → gold `salahiton` / pred `salahiyaton`
- 1× `jila` → gold `jala` / pred `jila`
- 1× `qarar` → gold `qaraar` / pred `qarar`
- 1× `sort e` → gold `soorat` / pred `sort e`
- 1× `aza` → gold `azan` / pred `aza`
- 1× `nateja` → gold `nateeja` / pred `nateja`
- 1× `kheel` → gold `khel` / pred `kheel`
- 1× `mashal` → gold `martial` / pred `mashal`
- 1× `sada e` → gold `sada` / pred `sada e`

### Top over_corrected (noisy → gold / pred)

- 8× `ke` → gold `ke` / pred `ka`
- 3× `den` → gold `den` / pred `dein`
- 2× `orangi` → gold `orangi` / pred `urgi`
- 2× `ata` → gold `ata` / pred `aata`
- 1× `qadria` → gold `qadria` / pred `qadriya`
- 1× `okara` → gold `okara` / pred `okarah`
- 1× `nuqsanat` → gold `nuqsanat` / pred `nuqsanaat`
- 1× `iftitah` → gold `iftitah` / pred `afteh`
- 1× `dabao` → gold `dabao` / pred `dabau`
- 1× `taya` → gold `taya` / pred `tayaye`
- 1× `abdur` → gold `abdur` / pred `abdul`
- 1× `alam` → gold `alam` / pred `aalam`
- 1× `chundrigar` → gold `chundrigar` / pred `chandrigar`
- 1× `ayoub` → gold `ayoub` / pred `ayub`
- 1× `pa k` → gold `pak` / pred `pa ke`
- 1× `too` → gold `too` / pred `to`
- 1× `door` → gold `door` / pred `dur`
- 1× `gharz` → gold `gharz` / pred `ghazar`
- 1× `parti` → gold `parti` / pred `partiy`
- 1× `phansti` → gold `phansti` / pred `phanstiy`
- 1× `khole` → gold `khole` / pred `khule`
- 1× `ul` → gold `ul` / pred `al`
- 1× `meeran` → gold `meeran` / pred `miraan`
- 1× `bi` → gold `bi` / pred `bhi`
- 1× `sir` → gold `sir` / pred `sar`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 2× `kamiyab` → gold `kamyaab` / pred `kamyab`
- 2× `he` → gold `hi` / pred `hai`
- 2× `apko` → gold `aap ko` / pred `aapko`
- 2× `cahlakiyan` → gold `chalakiyan` / pred `chalikiyan`
- 2× `sai` → gold `sahi` / pred `saiyi`
- 2× `apki` → gold `aap ki` / pred `aapki`
- 2× `kren` → gold `karen` / pred `karein`
- 2× `ly` → gold `liye` / pred `le`
- 2× `gaa` → gold `ga` / pred `gana`
- 1× `trf` → gold `taraf` / pred `tarif`
- 1× `sa ath` → gold `sath` / pred `saath aath`
- 1× `barha` → gold `bara` / pred `badlaa`
- 1× `sene` → gold `seene` / pred `saane`
- 1× `ittafaq` → gold `ittefaq` / pred `ittifaq`
- 1× `hare` → gold `haray` / pred `har`
- 1× `chomme` → gold `choome` / pred `chome`
- 1× `e mutehda` → gold `muttahida` / pred `e muthda`
- 1× `numaiynda` → gold `numainda` / pred `numayindah`
- 1× `inhe` → gold `inhein` / pred `unhein`
- 1× `apna en` → gold `apnayen` / pred `apna in`
- 1× `lhenga` → gold `lehnga` / pred `lho gaancha`
- 1× `or` → gold `mein` / pred `main`
- 1× `qk` → gold `kyunke` / pred `kyunkar`
- 1× `g` → gold `jee` / pred `ji`

## Worst 25 rows (by char edits)

**uci-04204** char_edits=14 CER=0.1228 WER=0.5294 tags=- guard=ok
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- pred:  `kashti chalti nahi chalani partiy hai, wah wah wah wah larki phanstiy nahi phansaani party hai. hahahahahaha.`

**uci-15129** char_edits=14 CER=0.1373 WER=0.4118 tags=- guard=ok
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- pred:  `khobrorat andaz sedha dil mein atarti hai baat allah pak inharn ajar atta farmaye aur hamne hidayat`

**uci-18020** char_edits=14 CER=0.1308 WER=0.2632 tags=- guard=ok
- noisy: `educators job k ly registration k waqt agar password bhol jy to login k ly kya krein kindly help`
- gold:  `educators job ke liye registration ke waqt agar password bhool jaye to login ke liye kya karein kindly help`
- pred:  `educators job ke le registration ka waqt agar password bhool jiye to login ke le kya karein please help`

**uci-02955** char_edits=11 CER=0.1264 WER=0.3333 tags=- guard=ok
- noisy: `1950 mein aap ko Aqwam-e-Mutehda mein Pakistan ka mustaqil numaiynda bana kar bheja gaya`
- gold:  `1950 mein aap ko aqwam muttahida mein pakistan ka mustaqil numainda bana kar bheja gaya`
- pred:  `1950 mein aap ko aqwam - - e muthda mein pakistan ka mustaqil numayindah bana kar bheja gaya`

**uci-10337** char_edits=11 CER=0.1078 WER=0.4118 tags=- guard=ok
- noisy: `Ap humesah mera sath cahlakiyan krty hain....zayada cahlakiyan na kiya kry meray sath ap sub log...`
- gold:  `aap hamesha mera sath chalakiyan karte hain.... zyada chalakiyan na kya karen mere sath aap sab log...`
- pred:  `aap humesa mera sath chalikiyan karte hain. zyada chalikiyan na kiya kare mere sath aap sab log.`

**uci-13707** char_edits=11 CER=0.1375 WER=0.3529 tags=- guard=ok
- noisy: `Ksm se yr sir shahid ko ek br yeh bt bolne ki khuwaish he reh gae h`
- gold:  `kasam se yaar sir shahid ko aik baar yeh baat bolnay ki khwahish hi reh gayi hai`
- pred:  `kamal se yaar sir shahid ko ek bura yeh baat bolnay ki khwabish hai reh gaye hai`

**uci-15782** char_edits=11 CER=0.2292 WER=0.5 tags=- guard=ok
- noisy: `Tamam preshanian dor ho jaen, dua frma den.`
- gold:  `tamaam pareshanian door ho jayen, dua farma den.`
- pred:  `tamaam panhanee dur ho jaein, dua farma dein.`

**uci-15848** char_edits=11 CER=0.2115 WER=0.25 tags=- guard=ok
- noisy: `Mery buchu KY any ki dua kr dy wo mujhy ml jy`
- gold:  `mere bachon ke aane ki dua kar de woh mujhe mil jaye`
- pred:  `mere bohat ke any ki dua kar de woh mujhe mil ji`

**uci-07921** char_edits=10 CER=0.1042 WER=0.2273 tags=- guard=ok
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- pred:  `5 lakh? toba 1000 m bhi bare. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-01226** char_edits=9 CER=0.0928 WER=0.2778 tags=- guard=ok
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- pred:  `rashid minhas ki salahiyaton ko jila bakhshne mein in ke tayaye abdul rasheed ka bohat badlaa haath hai`

**uci-03159** char_edits=9 CER=0.1579 WER=0.2308 tags=- guard=ok
- noisy: `Yh saadgi he tw h jo 18000 wala he lg rha h lhenga`
- gold:  `yeh saadgi hi to hai jo 18000 wala hi lag raha hai lehnga`
- pred:  `yeh saadgi hai to hai jo 18000 wala hi lag raha hai lho gaancha`

**uci-03519** char_edits=9 CER=0.0928 WER=0.2778 tags=- guard=ok
- noisy: `I love Lahore qalandars or ma agy bhi Lahore ko sport karo ga qk Lahore Lahore hai g`
- gold:  `i love lahore qalandars aur mein aage bhi lahore ko support karun ga kyunke lahore lahore hai jee`
- pred:  `i love lahore qalandars aur main aage bhi lahore ko sport karo ga kyunkar lahore lahore hai ji`

**uci-09994** char_edits=9 CER=0.2143 WER=0.375 tags=- guard=ok
- noisy: `Colour tab feel na karo apnay karnamay badlo`
- gold:  `colour tab feel na karo apne karname badlo`
- pred:  `colour baat feel na karo apne karne mein badlo`

**uci-10356** char_edits=9 CER=0.1607 WER=0.3333 tags=- guard=ok
- noisy: `Sun lyyy juch to khila dy behlgairtaaa😂 Hamesha khata hi ha`
- gold:  `sun lo kuch to khila de beghairat 😂 hamesha khata hi hai`
- pred:  `sun ly juch to khila de behlagairtaa😂 hamesha khata hi hai`

**uci-10854** char_edits=9 CER=0.1098 WER=0.3571 tags=- guard=ok
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- pred:  `pakistan ke 2 elaqe sahewal aur camelpoor tambasco paida karne ke liye mash ho hai`

**uci-14278** char_edits=9 CER=0.3462 WER=0.8 tags=- guard=ok
- noisy: `Aay ehl e zamana qdr Karo`
- gold:  `aye ahle zamana qadar karo`
- pred:  `aaye ehl e zamana qudra karo`

**uci-17869** char_edits=9 CER=0.1084 WER=0.2 tags=- guard=ok
- noisy: `Ye mil jai na is ko dery py ly k jaen gy khushboo b udhar e lagae ga is ko`
- gold:  `yeh mil jaye na is ko deray pe le ke jayen ge khushboo bhi udhar hi lagaye ga is ko`
- pred:  `yeh mil jaye na is ko deri pe le jane ge khushboo bhi udhar e lagaye ga is ko`

**uci-06830** char_edits=8 CER=0.0762 WER=0.2381 tags=- guard=ok
- noisy: `Mujhe puchna tha friends ap ne yeh watch buy ki to kitne din me apko receive hoi plz bata den...`
- gold:  `mujhe poochna tha friends aap ne yeh watch buy ki to kitne din mein aap ko receive hui please bata den...`
- pred:  `mujhe puche na tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`

**uci-09708** char_edits=8 CER=0.0889 WER=0.2941 tags=- guard=ok
- noisy: `Zabardast. Aor baz ghaddar to is kiliy hokomat aati hi wazarat diniy ki batiy karti hai`
- gold:  `zabardast. aur baaz ghadar to is ke liye hukumat aati hi vazarat dene ki baatein karti hai`
- pred:  `zabardast. aor baaz ghaddar to is ke liye hukumat aati hi wazarat deeni ki batiy karti hai`

**uci-12126** char_edits=8 CER=0.08 WER=0.4737 tags=- guard=ok
- noisy: `Sadar ke is amar ke khilaf Quomi assembly ke spaker Ghohar Ayoub ne Supreme Court mein rit kar di`
- gold:  `sadar ke is amar ke khilaaf qaumi assembly ke speaker ghohar ayoub ne supreme court mein writ kar di`
- pred:  `sadar ka is aamar ke khilaf qaumi assembly ke spaker ghohar ayoub ne supreme court mein roti kar di`

**uci-18960** char_edits=8 CER=0.1127 WER=0.2353 tags=- guard=ok
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- pred:  `hai jo apni walk par gana rahe thay aur boys ke saamne gana diya tha in ne`

**uci-19229** char_edits=8 CER=0.092 WER=0.2941 tags=- guard=ok
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- pred:  `hmm jab likes chahiye to video pe video banate hi aur request karte hi ke like use`

**uci-19313** char_edits=8 CER=0.3077 WER=0.4 tags=- guard=ok
- noisy: `Dono he sab to waday.....`
- gold:  `donon hi sab to waade.....`
- pred:  `dono hi sab to waday.`

**uci-04722** char_edits=7 CER=0.2593 WER=0.5714 tags=- guard=ok
- noisy: `Bari mehrabani ap ki 😉😉😜`
- gold:  `badi meherbani aap ki 😉 😉 😜`
- pred:  `badi mehrabani aap ki 😛) )`

**uci-05046** char_edits=7 CER=0.1167 WER=0.4667 tags=- guard=ok
- noisy: `Accha ek kaam kro hamare yahan a kr order krdo 😜😂😂😂`
- gold:  `acha aik kaam karo hamaare yahan aa kar order kar do 😜 😂 😂 😂`
- pred:  `acha ek kaam karo hamare yahan a kar order kar do 😜😂😂😂`

## vs rules: 46 rows better, 64 rows worse, 76 equal

### Largest regressions vs rules (top 25)

**uci-18020** +8 char edits
- noisy: `educators job k ly registration k waqt agar password bhol jy to login k ly kya krein kindly help`
- gold:  `educators job ke liye registration ke waqt agar password bhool jaye to login ke liye kya karein kindly help`
- rules: `educators job ke le registration ke waqt agar password bhool jy to login ke le kya karein kindly help`
- guarded: `educators job ke le registration ka waqt agar password bhool jiye to login ke le kya karein please help`

**uci-09994** +7 char edits
- noisy: `Colour tab feel na karo apnay karnamay badlo`
- gold:  `colour tab feel na karo apne karname badlo`
- rules: `colour tab feel na karo apne karnamay badlo`
- guarded: `colour baat feel na karo apne karne mein badlo`

**uci-03159** +6 char edits
- noisy: `Yh saadgi he tw h jo 18000 wala he lg rha h lhenga`
- gold:  `yeh saadgi hi to hai jo 18000 wala hi lag raha hai lehnga`
- rules: `yeh saadgi hi to hai jo 18000 wala hi lg raha hai lhenga`
- guarded: `yeh saadgi hai to hai jo 18000 wala hi lag raha hai lho gaancha`

**uci-12164** +5 char edits
- noisy: `Taqseem Hind ke bad Saghar Siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- gold:  `taqseem hind ke baad saghar siddiqui sher likhta tha, sher parhta tha, sher khata tha aur sher hi peeta tha`
- rules: `taqseem hind ke baad saghar siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- guarded: `taqseem hind ke baad sagheer siddiqui sher likhta tha, sher pharhta tha, sher khataa tha aur sher hi paya tha`

**uci-15782** +5 char edits
- noisy: `Tamam preshanian dor ho jaen, dua frma den.`
- gold:  `tamaam pareshanian door ho jayen, dua farma den.`
- rules: `tamam preshanian dor ho jaen, dua frma dein.`
- guarded: `tamaam panhanee dur ho jaein, dua farma dein.`

**uci-17869** +5 char edits
- noisy: `Ye mil jai na is ko dery py ly k jaen gy khushboo b udhar e lagae ga is ko`
- gold:  `yeh mil jaye na is ko deray pe le ke jayen ge khushboo bhi udhar hi lagaye ga is ko`
- rules: `yeh mil jaye na is ko dery pe le ke jaen ge khushboo bhi udhar e lagaye ga is ko`
- guarded: `yeh mil jaye na is ko deri pe le jane ge khushboo bhi udhar e lagaye ga is ko`

**uci-00913** +4 char edits
- noisy: `Lahore Allama Iqbal Airport Per Instrumental Landing System Ka Iftitah`
- gold:  `lahore allama iqbal airport par instrumental landing system ka iftitah`
- rules: `lahore allama iqbal airport par instrumental landing system ka iftitah`
- guarded: `lahore allama iqbal airport par instrumental landing system ka afteh`

**uci-02955** +4 char edits
- noisy: `1950 mein aap ko Aqwam-e-Mutehda mein Pakistan ka mustaqil numaiynda bana kar bheja gaya`
- gold:  `1950 mein aap ko aqwam muttahida mein pakistan ka mustaqil numainda bana kar bheja gaya`
- rules: `1950 mein aap ko aqwam-e-mutehda mein pakistan ka mustaqil numaiynda bana kar bheja gaya`
- guarded: `1950 mein aap ko aqwam - - e muthda mein pakistan ka mustaqil numayindah bana kar bheja gaya`

**uci-03786** +4 char edits
- noisy: `Mehnat mazdoori hotel mein nokri, truck driving, gharz zinda rehne ke liye inho ne kya kuch nahi kiya`
- gold:  `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rahne ke liye inhon ne kya kuch nahi kya`
- rules: `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rehne ke liye inhon ne kya kuch nahi kiya`
- guarded: `mehnat mazdoori hotel mein nakdi, truck driving, ghazar zinda rahne ke liye inhon ne kya kuch nahi kiya`

**uci-06368** +4 char edits
- noisy: `1954 mein in ki shadi Makhdoom ul Mulk Syed Ghulam Meeran Shah ki sahabzadi ke sath hui`
- gold:  `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahibzadi ke sath hui`
- rules: `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahabzadi ke sath hui`
- guarded: `1954 mein in ki shadi makhdoom al mulk syed ghulam miraan shah ki sahabzadi ke sath hui`

**uci-14278** +4 char edits
- noisy: `Aay ehl e zamana qdr Karo`
- gold:  `aye ahle zamana qadar karo`
- rules: `aaye ehl e zamana qdr karo`
- guarded: `aaye ehl e zamana qudra karo`

**uci-19143** +4 char edits
- noisy: `On hai Ye hona chaheay bhae`
- gold:  `on hai yeh hona chahiye bhai`
- rules: `on hai yeh hona chahiye bhai`
- guarded: `on hai yeh hona chaheeye bhaye`

**uci-00542** +3 char edits
- noisy: `Kisi K Sa ath Sahii Par Wo Nazar To`
- gold:  `kisi ke sath sahi par woh nazar to`
- rules: `kisi ke sa ath sahii par woh nazar to`
- guarded: `kisi ke saath aath sahi par woh nazar to`

**uci-04204** +3 char edits
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- rules: `kashti chalti nahi chalani parti hai, wah wah wah wah larki phansti nahi phnsani parti hai. hahahahahaha.`
- guarded: `kashti chalti nahi chalani partiy hai, wah wah wah wah larki phanstiy nahi phansaani party hai. hahahahahaha.`

**uci-10854** +3 char edits
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- rules: `pakistan ke 2 elaqe sahewal aur camelpor tambaco paida karne ke liye mash hor hai`
- guarded: `pakistan ke 2 elaqe sahewal aur camelpoor tambasco paida karne ke liye mash ho hai`

**uci-11067** +3 char edits
- noisy: `Orangi Town Se 1 Khatoon Ki Lash Baramad Shanakht Nahe Hosaki`
- gold:  `orangi town se 1 khatoon ki laash baraamad shanakht nahi ho saki`
- rules: `orangi town se 1 khatoon ki lash baramad shanakht nahi hosaki`
- guarded: `urgi town se 1 khatoon ki laash baromad shanakht nahi hosaki`

**uci-11465** +3 char edits
- noisy: `Orangi Me Firing Se Nadeem Janbahaq`
- gold:  `orangi mein firing se nadeem jaan bahaq`
- rules: `orangi mein firing se nadeem janbahaq`
- guarded: `urgi mein firing se nadeem janbahaq`

**uci-12126** +3 char edits
- noisy: `Sadar ke is amar ke khilaf Quomi assembly ke spaker Ghohar Ayoub ne Supreme Court mein rit kar di`
- gold:  `sadar ke is amar ke khilaaf qaumi assembly ke speaker ghohar ayoub ne supreme court mein writ kar di`
- rules: `sadar ke is amar ke khilaf quomi assembly ke spaker ghohar ayoub ne supreme court mein rit kar di`
- guarded: `sadar ka is aamar ke khilaf qaumi assembly ke spaker ghohar ayoub ne supreme court mein roti kar di`

**uci-15129** +3 char edits
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- rules: `khobrorat andaz seedha dil mein uterti hai baat allah pak inhrn ajar atta frmaen aur hamein hidayat`
- guarded: `khobrorat andaz sedha dil mein atarti hai baat allah pak inharn ajar atta farmaye aur hamne hidayat`

**uci-15487** +3 char edits
- noisy: `Queen Elizabeth got no chill...Wifi ka password and ghar kiraye pe de dete was too hilarious`
- gold:  `queen elizabeth got no chill... wifi ka password and ghar kiraaye pe de dete was too hilarious`
- rules: `queen elizabeth got no chill. wifi ka password and ghar kiraye pe de dete was to hilarious`
- guarded: `queen elizabeth got no chill. wifi ka password and ghar kareeyay pe de dete was too hilarious`

**uci-15848** +3 char edits
- noisy: `Mery buchu KY any ki dua kr dy wo mujhy ml jy`
- gold:  `mere bachon ke aane ki dua kar de woh mujhe mil jaye`
- rules: `mere buchu ke any ki dua kar de woh mujhe ml jy`
- guarded: `mere bohat ke any ki dua kar de woh mujhe mil ji`

**uci-00897** +2 char edits
- noisy: `Nuqsanat Ka Muawza Ada Karengy`
- gold:  `nuqsanat ka muawza ada karenge`
- rules: `nuqsanat ka muawza ada karenge`
- guarded: `nuqsanaat ka muawza ada karengy`

**uci-01226** +2 char edits
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- rules: `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke taya abdur rasheed ka bohat barha hath hai`
- guarded: `rashid minhas ki salahiyaton ko jila bakhshne mein in ke tayaye abdul rasheed ka bohat badlaa haath hai`

**uci-03156** +2 char edits
- noisy: `Kia sadgi hai bilkul sunnat ke mutabiq , Pakistan ke ghareeb logon ko chahiye ye sadgi apna en`
- gold:  `kya saadgi hai bilkul sunnat ke mutabiq, pakistan ke ghareeb logon ko chahiye yeh saadgi apnayen`
- rules: `kya sadgi hai bilkul sunnat ke mutabiq, pakistan ke ghareeb logon ko chahiye yeh sadgi apna en`
- guarded: `kya sadgi hai bilkul sunnat ka mutabiq, pakistan ke ghareeb logon ko chahiye yeh sadgi apna in`

**uci-03554** +2 char edits
- noisy: `Rang baz team me rakhy hue Hy match Jeet Jaye bari baat Hy trophy to buhat door hy`
- gold:  `rang baaz team mein rakhe huye hai match jeet jaye badi baat hai trophy to bohat door hai`
- rules: `rang baz team mein rakhe hue hai match jeet jaye bari baat hai trophy to bohat door hai`
- guarded: `rang baz team mein rakhe hue hai match jeet jaye bari baat hai trophy to bohat dur hai`
