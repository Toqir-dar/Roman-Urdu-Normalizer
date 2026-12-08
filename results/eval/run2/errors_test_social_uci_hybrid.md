# Errors: test_social_uci / hybrid

- rows: 186 · CER 0.0662 · WER 0.2177
- rows with any word error: 151
- share of all char edits from the worst 10 rows: **18.7%**; from the worst 10% (18 rows): **30.2%**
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
| missed | 171 | 159 | 11 | 1 | 0 |
| over_corrected | 44 | 25 | 3 | 16 | 0 |
| wrong_fix | 124 | 121 | 2 | 1 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `the` → gold `thay` / pred `the`
- 3× `main` → gold `mein` / pred `main`
- 3× `hue` → gold `huye` / pred `hue`
- 3× `kiya` → gold `kya` / pred `kiya`
- 3× `app` → gold `aap` / pred `app`
- 2× `sadgi` → gold `saadgi` / pred `sadgi`
- 2× `bari` → gold `badi` / pred `bari`
- 2× `ek` → gold `aik` / pred `ek`
- 2× `a` → gold `aa` / pred `a`
- 2× `tulba` → gold `talba` / pred `tulba`
- 2× `shamil` → gold `shaamil` / pred `shamil`
- 2× `m` → gold `mein` / pred `m`
- 2× `aor` → gold `aur` / pred `aor`
- 2× `bus` → gold `bas` / pred `bus`
- 2× `masha allah` → gold `mashallah` / pred `masha allah`
- 2× `lanat` → gold `laanat` / pred `lanat`
- 1× `akhri` → gold `aakhri` / pred `akhri`
- 1× `ashray` → gold `ashre` / pred `ashray`
- 1× `barishon` → gold `baarishon` / pred `barishon`
- 1× `baldyati` → gold `baldiyati` / pred `baldyati`
- 1× `josh o` → gold `josh` / pred `josh o`
- 1× `kharosh` → gold `wa kharosh` / pred `kharosh`
- 1× `haqiqat` → gold `haqeeqat` / pred `haqiqat`
- 1× `mehsoos` → gold `mahsoos` / pred `mehsoos`
- 1× `salahiyaton` → gold `salahiton` / pred `salahiyaton`

### Top over_corrected (noisy → gold / pred)

- 3× `den` → gold `den` / pred `dein`
- 2× `too` → gold `too` / pred `to`
- 2× `orangi` → gold `orangi` / pred `urgi`
- 1× `qadria` → gold `qadria` / pred `qadriya`
- 1× `okara` → gold `okara` / pred `okarah`
- 1× `nuqsanat` → gold `nuqsanat` / pred `nuqsanaat`
- 1× `dabao` → gold `dabao` / pred `dabau`
- 1× `taya` → gold `taya` / pred `tayaye`
- 1× `abdur` → gold `abdur` / pred `abdul`
- 1× `alam` → gold `alam` / pred `aalam`
- 1× `ayoub` → gold `ayoub` / pred `ayub`
- 1× `pa k` → gold `pak` / pred `pa ke`
- 1× `gharz` → gold `gharz` / pred `ghazar`
- 1× `parti` → gold `parti` / pred `partiy`
- 1× `phansti` → gold `phansti` / pred `phanstiy`
- 1× `khole` → gold `khole` / pred `khule`
- 1× `meeran` → gold `meeran` / pred `miraan`
- 1× `bi` → gold `bi` / pred `bhi`
- 1× `pori` → gold `pori` / pred `poori`
- 1× `janu` → gold `janu` / pred `jana`
- 1× `tu` → gold `tu` / pred `to`
- 1× `milnay` → gold `milnay` / pred `milne`
- 1× `mulla` → gold `mulla` / pred `mula`
- 1× `camelpor` → gold `camelpor` / pred `camelpoor`
- 1× `rehmani` → gold `rehmani` / pred `rahmani`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 2× `kamiyab` → gold `kamyaab` / pred `kamyab`
- 2× `apko` → gold `aap ko` / pred `aapko`
- 2× `cahlakiyan` → gold `chalakiyan` / pred `chalikiyan`
- 2× `sai` → gold `sahi` / pred `saiyi`
- 2× `apki` → gold `aap ki` / pred `aapki`
- 2× `kren` → gold `karen` / pred `karein`
- 2× `ly` → gold `liye` / pred `le`
- 2× `gaa` → gold `ga` / pred `gaana`
- 1× `trf` → gold `taraf` / pred `tarif`
- 1× `sahii` → gold `sahi` / pred `aath sahi`
- 1× `jila` → gold `jala` / pred `zilla`
- 1× `sene` → gold `seene` / pred `saane`
- 1× `ittafaq` → gold `ittefaq` / pred `ittifaq`
- 1× `hare` → gold `haray` / pred `har`
- 1× `howae` → gold `huye` / pred `hue`
- 1× `chomme` → gold `choome` / pred `chome`
- 1× `e mutehda` → gold `muttahida` / pred `e muthda`
- 1× `numaiynda` → gold `numainda` / pred `numayindah`
- 1× `apna en` → gold `apnayen` / pred `apna in`
- 1× `or` → gold `mein` / pred `main`
- 1× `qk` → gold `kyunke` / pred `kyunki`
- 1× `g` → gold `jee` / pred `ji`
- 1× `tme` → gold `tumhein` / pred `time`
- 1× `na` → gold `jee` / pred `ji`

## Worst 25 rows (by char edits)

**uci-19229** char_edits=16 CER=0.1839 WER=0.3529 tags=-
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- pred:  `hmmm jab likes chahiye to video pe video banate hey or request karte hey ke like us`
- llm:   `hmm jab likes chahiye to video pe video banate hi aur request karte hi ke like use`

**uci-04204** char_edits=14 CER=0.1228 WER=0.5294 tags=-
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- pred:  `kashti chalti nahi chalani partiy hai, wah wah wah wah larki phanstiy nahi phansaani party hai. hahahahahaha.`

**uci-09708** char_edits=13 CER=0.1444 WER=0.4706 tags=-
- noisy: `Zabardast. Aor baz ghaddar to is kiliy hokomat aati hi wazarat diniy ki batiy karti hai`
- gold:  `zabardast. aur baaz ghadar to is ke liye hukumat aati hi vazarat dene ki baatein karti hai`
- pred:  `zabardast. aor baaz ghaddar to is kiliy hokomat aati hi wazarat deeni ki batiy karti hai`
- llm:   `zabardast. aor baaz ghaddar to is ke liye hukumat aati hi wazarat deeni ki batiy karti hai`

**uci-18960** char_edits=13 CER=0.1831 WER=0.3529 tags=-
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- pred:  `hai jo apni walk par gaana rahe the aur boys ke samne gaana diya tha in ne`
- llm:   `hai jo apni walk par gana rahe thay aur boys ke saamne gana diya tha in ne`

**uci-04386** char_edits=11 CER=0.1467 WER=0.25 tags=-
- noisy: `Qasm se Chlo na time nikalo So that we can do in what we r best 😂😂😂😂`
- gold:  `kasam se chalo na time nikalo so that we can do in what we are best 😂 😂 😂 😂`
- pred:  `qism se chalo na time nikalo so that we can do in what we r best 😂`
- llm:   `qism se chalo na time nikalo so that we can do in what we are best 😂😂😂😂`

**uci-07921** char_edits=11 CER=0.1146 WER=0.2727 tags=-
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- pred:  `5 lakh? toba 1000 m bhi bare.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`
- llm:   `5 lakh? toba 1000 m bhi bare. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-10337** char_edits=11 CER=0.1078 WER=0.4118 tags=-
- noisy: `Ap humesah mera sath cahlakiyan krty hain....zayada cahlakiyan na kiya kry meray sath ap sub log...`
- gold:  `aap hamesha mera sath chalakiyan karte hain.... zyada chalakiyan na kya karen mere sath aap sab log...`
- pred:  `aap humesa mera sath chalikiyan karte hain. zyada chalikiyan na kiya kare mere sath aap sab log.`

**uci-10356** char_edits=11 CER=0.1964 WER=0.3333 tags=-
- noisy: `Sun lyyy juch to khila dy behlgairtaaa😂 Hamesha khata hi ha`
- gold:  `sun lo kuch to khila de beghairat 😂 hamesha khata hi hai`
- pred:  `sun liye juch to khila de behlagairtaa😂 hamesha khata hi hai`
- llm:   `sun ly juch to khila de behlagairtaa😂 hamesha khata hi hai`

**uci-13707** char_edits=11 CER=0.1375 WER=0.2941 tags=-
- noisy: `Ksm se yr sir shahid ko ek br yeh bt bolne ki khuwaish he reh gae h`
- gold:  `kasam se yaar sir shahid ko aik baar yeh baat bolnay ki khwahish hi reh gayi hai`
- pred:  `kamal se yaar sir shahid ko ek bura yeh baat bolne ki khwabish hi reh gayi hai`
- llm:   `kamal se yaar sir shahid ko ek bura yeh baat bolnay ki khwabish hai reh gaye hai`

**uci-05928** char_edits=10 CER=0.125 WER=0.2353 tags=-
- noisy: `Nazm o zabt ke paband aur barob judge ke tor par un ki dhak beth chuki thi`
- gold:  `nazam wa zabt ke paband aur baroab judge ke taur par un ki dhaak baith chuki thi`
- pred:  `nazam o zabt ke paband aur barob judge ke tor par un ki dekh baith chuki thi`
- llm:   `nazam wa zabt ke paband aur barob judge ke taur par un ki dekh baith chuki thi`

**uci-11734** char_edits=10 CER=0.087 WER=0.2381 tags=-
- noisy: `England meinkhelne ka wasi tajurba aur all rounder hone ke bawajud phele world cup ke squad mein shamil na the`
- gold:  `england mein khelne ka wasee tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shaamil na thay`
- pred:  `england meinkhlen ka waisi tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shamil na the`
- llm:   `england meinkhlen ka waisi tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shaamil na thay`

**uci-15129** char_edits=10 CER=0.098 WER=0.2941 tags=-
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- pred:  `khobrorat andaz seedha dil mein atarti hai baat allah pak inharn ajar atta farmaye aur hamein hidayat`
- llm:   `khobrorat andaz sedha dil mein atarti hai baat allah pak inharn ajar atta farmaye aur hamne hidayat`

**uci-19939** char_edits=10 CER=0.1316 WER=0.25 tags=-
- noisy: `Bss ehsay hi kisi ko support karnay nahi lag jaya karo bajaye usko jannay ke .`
- gold:  `bas aise hi kisi ko support karne nahi lag jaya karo bajaye us ko jaanne ke.`
- pred:  `bas ehsay hi kisi ko support karne nahi lag jaya karo bajaye usko jannay ke.`
- llm:   `bas aise hi kisi ko support karne nahi lag jaya karo bajaye usko jaane ke.`

**uci-01226** char_edits=9 CER=0.0928 WER=0.2778 tags=-
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- pred:  `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke tayaye abdul rasheed ka bohat barha haath hai`
- llm:   `rashid minhas ki salahiyaton ko jila bakhshne mein in ke tayaye abdul rasheed ka bohat badlaa haath hai`

**uci-05046** char_edits=9 CER=0.15 WER=0.4667 tags=-
- noisy: `Accha ek kaam kro hamare yahan a kr order krdo 😜😂😂😂`
- gold:  `acha aik kaam karo hamaare yahan aa kar order kar do 😜 😂 😂 😂`
- pred:  `acha ek kaam karo hamare yahan a kar order kar do 😜😂`
- llm:   `acha ek kaam karo hamare yahan a kar order kar do 😜😂😂😂`

**uci-10854** char_edits=9 CER=0.1098 WER=0.3571 tags=-
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- pred:  `pakistan ke 2 elaqe sahewal aur camelpoor tambasco paida karne ke liye mash ho hai`

**uci-14278** char_edits=9 CER=0.3462 WER=0.8 tags=-
- noisy: `Aay ehl e zamana qdr Karo`
- gold:  `aye ahle zamana qadar karo`
- pred:  `aaye ehl e zamana qudra karo`

**uci-02955** char_edits=8 CER=0.092 WER=0.2 tags=-
- noisy: `1950 mein aap ko Aqwam-e-Mutehda mein Pakistan ka mustaqil numaiynda bana kar bheja gaya`
- gold:  `1950 mein aap ko aqwam muttahida mein pakistan ka mustaqil numainda bana kar bheja gaya`
- pred:  `1950 mein aap ko aqwam-e-muthda mein pakistan ka mustaqil numayindah bana kar bheja gaya`
- llm:   `1950 mein aap ko aqwam - - e muthda mein pakistan ka mustaqil numayindah bana kar bheja gaya`

**uci-03519** char_edits=8 CER=0.0825 WER=0.2778 tags=-
- noisy: `I love Lahore qalandars or ma agy bhi Lahore ko sport karo ga qk Lahore Lahore hai g`
- gold:  `i love lahore qalandars aur mein aage bhi lahore ko support karun ga kyunke lahore lahore hai jee`
- pred:  `i love lahore qalandars aur main aage bhi lahore ko sport karo ga kyunki lahore lahore hai ji`
- llm:   `i love lahore qalandars aur main aage bhi lahore ko sport karo ga kyunkar lahore lahore hai ji`

**uci-06830** char_edits=8 CER=0.0762 WER=0.2381 tags=-
- noisy: `Mujhe puchna tha friends ap ne yeh watch buy ki to kitne din me apko receive hoi plz bata den...`
- gold:  `mujhe poochna tha friends aap ne yeh watch buy ki to kitne din mein aap ko receive hui please bata den...`
- pred:  `mujhe puche na tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`

**uci-15848** char_edits=8 CER=0.1538 WER=0.25 tags=-
- noisy: `Mery buchu KY any ki dua kr dy wo mujhy ml jy`
- gold:  `mere bachon ke aane ki dua kar de woh mujhe mil jaye`
- pred:  `mere buchu ke any ki dua kar de woh mujhe mil ji`
- llm:   `mere bohat ke any ki dua kar de woh mujhe mil ji`

**uci-17063** char_edits=8 CER=0.086 WER=0.3 tags=-
- noisy: `V,good.fixit walon k sath mil kar bhi kaam kren i think unka bhi aisa hi mission hay.`
- gold:  `very, good. fixit walon ke sath mil kar bhi kaam karen i think un ka bhi aisa hi mission hai.`
- pred:  `bhi,good.fixit walon ke sath mil kar bhi kaam karein i think unka bhi aisa hi mission hai.`
- llm:   `bhai, good fixit walon ke sath mil kar bhi kaam karein i think unka bhi aisa hi mission hai.`

**uci-19313** char_edits=8 CER=0.3077 WER=0.4 tags=-
- noisy: `Dono he sab to waday.....`
- gold:  `donon hi sab to waade.....`
- pred:  `dono hi sab to waday.`

**uci-00373** char_edits=7 CER=0.2121 WER=0.5556 tags=-
- noisy: `Haha Razzaque bhai ko b😂😂😂😂`
- gold:  `haha razzaque bhai ko bhi 😂 😂 😂 😂`
- pred:  `haha razzaque bhai ko bhi😂`
- llm:   `haha razzaque bhai ko bhi😂😂😂😂`

**uci-05626** char_edits=7 CER=0.0737 WER=0.2222 tags=-
- noisy: `Muaashre mein khuwateen ke maqaam ke hawale se Reham Khan ne apne khayalaat ka izhaar kuch yun kiya`
- gold:  `muashre mein khwateen ke muqaam ke hawale se reham khan ne apne khayalat ka izhaar kuch yun kya`
- pred:  `muaashre mein kuwaitain ke muqaam ke hawale se reham khan ne apne khayalata ka izhaar kuch yun kiya`

## vs rules: 29 rows better, 53 rows worse, 104 equal

### Largest regressions vs rules (top 25)

**uci-18960** +5 char edits
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- rules: `hai jo apn walk par gaa rahe the aur boys ke samne gaa diya tha in ne`
- hybrid: `hai jo apni walk par gaana rahe the aur boys ke samne gaana diya tha in ne`

**uci-14278** +4 char edits
- noisy: `Aay ehl e zamana qdr Karo`
- gold:  `aye ahle zamana qadar karo`
- rules: `aaye ehl e zamana qdr karo`
- hybrid: `aaye ehl e zamana qudra karo`

**uci-04204** +3 char edits
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- rules: `kashti chalti nahi chalani parti hai, wah wah wah wah larki phansti nahi phnsani parti hai. hahahahahaha.`
- hybrid: `kashti chalti nahi chalani partiy hai, wah wah wah wah larki phanstiy nahi phansaani party hai. hahahahahaha.`

**uci-05928** +3 char edits
- noisy: `Nazm o zabt ke paband aur barob judge ke tor par un ki dhak beth chuki thi`
- gold:  `nazam wa zabt ke paband aur baroab judge ke taur par un ki dhaak baith chuki thi`
- rules: `nazm o zabt ke paband aur barob judge ke tor par un ki dhak baith chuki thi`
- hybrid: `nazam o zabt ke paband aur barob judge ke tor par un ki dekh baith chuki thi`

**uci-06368** +3 char edits
- noisy: `1954 mein in ki shadi Makhdoom ul Mulk Syed Ghulam Meeran Shah ki sahabzadi ke sath hui`
- gold:  `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahibzadi ke sath hui`
- rules: `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahabzadi ke sath hui`
- hybrid: `1954 mein in ki shadi makhdoom ul mulk syed ghulam miraan shah ki sahabzadi ke sath hui`

**uci-10854** +3 char edits
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- rules: `pakistan ke 2 elaqe sahewal aur camelpor tambaco paida karne ke liye mash hor hai`
- hybrid: `pakistan ke 2 elaqe sahewal aur camelpoor tambasco paida karne ke liye mash ho hai`

**uci-11067** +3 char edits
- noisy: `Orangi Town Se 1 Khatoon Ki Lash Baramad Shanakht Nahe Hosaki`
- gold:  `orangi town se 1 khatoon ki laash baraamad shanakht nahi ho saki`
- rules: `orangi town se 1 khatoon ki lash baramad shanakht nahi hosaki`
- hybrid: `urgi town se 1 khatoon ki laash baromad shanakht nahi hosaki`

**uci-11465** +3 char edits
- noisy: `Orangi Me Firing Se Nadeem Janbahaq`
- gold:  `orangi mein firing se nadeem jaan bahaq`
- rules: `orangi mein firing se nadeem janbahaq`
- hybrid: `urgi mein firing se nadeem janbahaq`

**uci-12164** +3 char edits
- noisy: `Taqseem Hind ke bad Saghar Siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- gold:  `taqseem hind ke baad saghar siddiqui sher likhta tha, sher parhta tha, sher khata tha aur sher hi peeta tha`
- rules: `taqseem hind ke baad saghar siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- hybrid: `taqseem hind ke baad sagheer siddiqui sher likhta tha, sher pharhta tha, sher khataa tha aur sher hi peta tha`

**uci-19229** +3 char edits
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- rules: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- hybrid: `hmmm jab likes chahiye to video pe video banate hey or request karte hey ke like us`

**uci-00542** +2 char edits
- noisy: `Kisi K Sa ath Sahii Par Wo Nazar To`
- gold:  `kisi ke sath sahi par woh nazar to`
- rules: `kisi ke sa ath sahii par woh nazar to`
- hybrid: `kisi ke sath aath sahi par woh nazar to`

**uci-01226** +2 char edits
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- rules: `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke taya abdur rasheed ka bohat barha hath hai`
- hybrid: `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke tayaye abdul rasheed ka bohat barha haath hai`

**uci-03786** +2 char edits
- noisy: `Mehnat mazdoori hotel mein nokri, truck driving, gharz zinda rehne ke liye inho ne kya kuch nahi kiya`
- gold:  `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rahne ke liye inhon ne kya kuch nahi kya`
- rules: `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rehne ke liye inhon ne kya kuch nahi kiya`
- hybrid: `mehnat mazdoori hotel mein naukri, truck driving, ghazar zinda rahne ke liye inhon ne kya kuch nahi kiya`

**uci-05626** +2 char edits
- noisy: `Muaashre mein khuwateen ke maqaam ke hawale se Reham Khan ne apne khayalaat ka izhaar kuch yun kiya`
- gold:  `muashre mein khwateen ke muqaam ke hawale se reham khan ne apne khayalat ka izhaar kuch yun kya`
- rules: `muaashre mein khuwateen ke maqaam ke hawale se reham khan ne apne khayalaat ka izhaar kuch yun kiya`
- hybrid: `muaashre mein kuwaitain ke muqaam ke hawale se reham khan ne apne khayalata ka izhaar kuch yun kiya`

**uci-06830** +2 char edits
- noisy: `Mujhe puchna tha friends ap ne yeh watch buy ki to kitne din me apko receive hoi plz bata den...`
- gold:  `mujhe poochna tha friends aap ne yeh watch buy ki to kitne din mein aap ko receive hui please bata den...`
- rules: `mujhe puchna tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`
- hybrid: `mujhe puche na tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`

**uci-10521** +2 char edits
- noisy: `Mera matlab hai tu na ayi bus kabhi milnay`
- gold:  `mera matlab hai tu na aayi bas kabhi milnay`
- rules: `mera matlab hai tu na aayi bus kabhi milnay`
- hybrid: `mera matlab hai tu na aayi bus kabhi milne`

**uci-11414** +2 char edits
- noisy: `Elaqa Rehmani Khel Me Mamoli Takrar Per Police Constable Qatal`
- gold:  `ilaqa rehmani khel mein mamooli takraar par police constable qatl`
- rules: `elaqa rehmani khel mein mamoli takrar par police constable qatal`
- hybrid: `elaqa rahmani khel mein mamoli takarar par police constable qatal`

**uci-12085** +2 char edits
- noisy: `Imran Khan ka kehna tha kay woh apni masrof zindagi ki wajah say inhein waqt nahi dey patey thay`
- gold:  `imran khan ka kehna tha ke woh apni masroof zindagi ki wajah se inhein waqt nahi de pate thay`
- rules: `imran khan ka kehna tha ke woh apni masrof zindagi ki wajah se inhein waqt nahi de patey the`
- hybrid: `imran khan ka kehna tha ke woh apni masrof zindagi ki wajah se inhein waqt nahi diye patte the`

**uci-12126** +2 char edits
- noisy: `Sadar ke is amar ke khilaf Quomi assembly ke spaker Ghohar Ayoub ne Supreme Court mein rit kar di`
- gold:  `sadar ke is amar ke khilaaf qaumi assembly ke speaker ghohar ayoub ne supreme court mein writ kar di`
- rules: `sadar ke is amar ke khilaf quomi assembly ke spaker ghohar ayoub ne supreme court mein rit kar di`
- hybrid: `sadar ke is aamar ke khilaf qaumi assembly ke spaker ghohar ayoub ne supreme court mein roti kar di`

**uci-12194** +2 char edits
- noisy: `Susti aur kahli un ko sakht na pasnd thi`
- gold:  `susti aur kahili un ko sakht na pasand thi`
- rules: `susti aur kahli un ko sakht na pasnd thi`
- hybrid: `sustaai aur kehli un ko sakht na pasand thi`

**uci-19038** +2 char edits
- noisy: `Wow rude ik chikni chameli ok`
- gold:  `wow rude aik chikni chameli ok`
- rules: `wow rude ik chikni chameli ok`
- hybrid: `wow rude ek chakni chameli ok`

**uci-00448** +1 char edits
- noisy: `Agreed with attaria qadria`
- gold:  `agreed with attaria qadria`
- rules: `agreed with attaria qadria`
- hybrid: `agreed with attaria qadriya`

**uci-00776** +1 char edits
- noisy: `Okara Me Tagra Muqabla Hoga`
- gold:  `okara mein tagra muqabla hoga`
- rules: `okara mein tagra muqabla hoga`
- hybrid: `okarah mein tagra muqabla hoga`

**uci-00897** +1 char edits
- noisy: `Nuqsanat Ka Muawza Ada Karengy`
- gold:  `nuqsanat ka muawza ada karenge`
- rules: `nuqsanat ka muawza ada karenge`
- hybrid: `nuqsanaat ka muawza ada karenge`

**uci-00975** +1 char edits
- noisy: `Haqiqat yeh hai ke main is hawale se koi dabao mehsoos nahi karti.`
- gold:  `haqeeqat yeh hai ke mein is hawale se koi dabao mahsoos nahi karti.`
- rules: `haqiqat yeh hai ke main is hawale se koi dabao mehsoos nahi karti.`
- hybrid: `haqiqat yeh hai ke main is hawale se koi dabau mehsoos nahi karti.`
