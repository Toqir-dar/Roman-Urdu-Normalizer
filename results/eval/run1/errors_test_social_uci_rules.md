# Errors: test_social_uci / rules

- rows: 186 · CER 0.0619 · WER 0.2255
- rows with any word error: 151
- share of all char edits from the worst 10 rows: **19.2%**; from the worst 10% (18 rows): **30.6%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 2 | 1.5% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 297 | 280 | 15 | 2 | 0 |
| over_corrected | 11 | 5 | 3 | 3 | 0 |
| wrong_fix | 44 | 43 | 1 | 0 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `the` → gold `thay` / pred `the`
- 3× `main` → gold `mein` / pred `main`
- 3× `hue` → gold `huye` / pred `hue`
- 3× `kiya` → gold `kya` / pred `kiya`
- 3× `app` → gold `aap` / pred `app`
- 2× `khilaf` → gold `khilaaf` / pred `khilaf`
- 2× `sadgi` → gold `saadgi` / pred `sadgi`
- 2× `lg` → gold `lag` / pred `lg`
- 2× `baz` → gold `baaz` / pred `baz`
- 2× `bari` → gold `badi` / pred `bari`
- 2× `ek` → gold `aik` / pred `ek`
- 2× `a` → gold `aa` / pred `a`
- 2× `tulba` → gold `talba` / pred `tulba`
- 2× `shamil` → gold `shaamil` / pred `shamil`
- 2× `m` → gold `mein` / pred `m`
- 2× `aor` → gold `aur` / pred `aor`
- 2× `cahlakiyan` → gold `chalakiyan` / pred `cahlakiyan`
- 2× `bus` → gold `bas` / pred `bus`
- 2× `tu` → gold `to` / pred `tu`
- 2× `sai` → gold `sahi` / pred `sai`
- 2× `masha allah` → gold `mashallah` / pred `masha allah`
- 2× `jaen` → gold `jayen` / pred `jaen`
- 2× `jy` → gold `jaye` / pred `jy`
- 2× `lanat` → gold `laanat` / pred `lanat`
- 2× `gaa` → gold `ga` / pred `gaa`

### Top over_corrected (noisy → gold / pred)

- 3× `den` → gold `den` / pred `dein`
- 2× `too` → gold `too` / pred `to`
- 1× `pa k` → gold `pak` / pred `pa ke`
- 1× `bi` → gold `bi` / pred `bhi`
- 1× `pori` → gold `pori` / pred `poori`
- 1× `thay` → gold `thay` / pred `the`
- 1× `mna` → gold `mna` / pred `mana`
- 1× `aya` → gold `aya` / pred `aaya`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 2× `kamiyab` → gold `kamyaab` / pred `kamyab`
- 2× `apko` → gold `aap ko` / pred `aapko`
- 2× `apki` → gold `aap ki` / pred `aapki`
- 2× `kren` → gold `karen` / pred `karein`
- 2× `ly` → gold `liye` / pred `le`
- 1× `jila` → gold `jala` / pred `zilla`
- 1× `howae` → gold `huye` / pred `hue`
- 1× `or` → gold `mein` / pred `main`
- 1× `qk` → gold `kyunke` / pred `kyunki`
- 1× `g` → gold `jee` / pred `ji`
- 1× `na` → gold `jee` / pred `ji`
- 1× `hu` → gold `ho` / pred `hoon`
- 1× `neechay` → gold `niche` / pred `neeche`
- 1× `g` → gold `gi` / pred `ji`
- 1× `kry` → gold `karen` / pred `kare`
- 1× `lyyy` → gold `lo` / pred `liye`
- 1× `behlgairtaaa` → gold `beghairat` / pred `behlgairta`
- 1× `mer` → gold `mar` / pred `mere`
- 1× `gy` → gold `gaye` / pred `ge`
- 1× `walo` → gold `walon` / pred `walo kyun`
- 1× `ku yaad` → gold `ko yaad` / pred `yaad`
- 1× `knsa` → gold `konsa` / pred `kaunsa`
- 1× `apka` → gold `aap ka` / pred `aapka`
- 1× `aay` → gold `aye` / pred `aaye`

## Worst 25 rows (by char edits)

**uci-09708** char_edits=15 CER=0.1667 WER=0.5294 tags=-
- noisy: `Zabardast. Aor baz ghaddar to is kiliy hokomat aati hi wazarat diniy ki batiy karti hai`
- gold:  `zabardast. aur baaz ghadar to is ke liye hukumat aati hi vazarat dene ki baatein karti hai`
- pred:  `zabardast. aor baz ghaddar to is kiliy hokomat aati hi wazarat diniy ki batiy karti hai`

**uci-10337** char_edits=14 CER=0.1373 WER=0.4118 tags=-
- noisy: `Ap humesah mera sath cahlakiyan krty hain....zayada cahlakiyan na kiya kry meray sath ap sub log...`
- gold:  `aap hamesha mera sath chalakiyan karte hain.... zyada chalakiyan na kya karen mere sath aap sab log...`
- pred:  `aap humesah mera sath cahlakiyan karte hain. zyada cahlakiyan na kiya kare mere sath aap sab log.`

**uci-19229** char_edits=13 CER=0.1494 WER=0.4118 tags=-
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- pred:  `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`

**uci-04204** char_edits=11 CER=0.0965 WER=0.3529 tags=-
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- pred:  `kashti chalti nahi chalani parti hai, wah wah wah wah larki phansti nahi phnsani parti hai. hahahahahaha.`

**uci-04386** char_edits=11 CER=0.1467 WER=0.3 tags=-
- noisy: `Qasm se Chlo na time nikalo So that we can do in what we r best 😂😂😂😂`
- gold:  `kasam se chalo na time nikalo so that we can do in what we are best 😂 😂 😂 😂`
- pred:  `qasm se chlo na time nikalo so that we can do in what we r best 😂`

**uci-11514** char_edits=11 CER=0.1089 WER=0.3889 tags=-
- noisy: `Dehshatgardi Ka Shikar Afrad K Ahlay Khana Or Eid K Roz Apnay Faraiz Nibhany Walo Ku Yaad Rakhiay`
- gold:  `dehshatgardi ka shikaar afraad ke ahle khana aur eid ke roz apne faraiz nibhane walon ko yaad rakhiye`
- pred:  `dehshatgardi ka shikar afrad ke ahlay khana aur eid ke roz apne faraiz nibhany walo kyun yaad rakhiay`

**uci-15129** char_edits=11 CER=0.1078 WER=0.2941 tags=-
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- pred:  `khobrorat andaz seedha dil mein uterti hai baat allah pak inhrn ajar atta frmaen aur hamein hidayat`

**uci-07921** char_edits=10 CER=0.1042 WER=0.2727 tags=-
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- pred:  `5 lakh? toba 1000 m bhi bure.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-10356** char_edits=10 CER=0.1786 WER=0.3333 tags=-
- noisy: `Sun lyyy juch to khila dy behlgairtaaa😂 Hamesha khata hi ha`
- gold:  `sun lo kuch to khila de beghairat 😂 hamesha khata hi hai`
- pred:  `sun liye juch to khila de behlgairta😂 hamesha khata hi hai`

**uci-11734** char_edits=10 CER=0.087 WER=0.3333 tags=-
- noisy: `England meinkhelne ka wasi tajurba aur all rounder hone ke bawajud phele world cup ke squad mein shamil na the`
- gold:  `england mein khelne ka wasee tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shaamil na thay`
- pred:  `england meinkhelne ka wasi tajurba aur all rounder hone ke bawajud phele world cup ke squad mein shamil na the`

**uci-13707** char_edits=10 CER=0.125 WER=0.2941 tags=-
- noisy: `Ksm se yr sir shahid ko ek br yeh bt bolne ki khuwaish he reh gae h`
- gold:  `kasam se yaar sir shahid ko aik baar yeh baat bolnay ki khwahish hi reh gayi hai`
- pred:  `ksm se yaar sir shahid ko ek br yeh baat bolne ki khuwaish hi reh gayi hai`

**uci-19939** char_edits=10 CER=0.1316 WER=0.25 tags=-
- noisy: `Bss ehsay hi kisi ko support karnay nahi lag jaya karo bajaye usko jannay ke .`
- gold:  `bas aise hi kisi ko support karne nahi lag jaya karo bajaye us ko jaanne ke.`
- pred:  `bas ehsay hi kisi ko support karne nahi lag jaya karo bajaye usko jannay ke.`

**uci-05046** char_edits=9 CER=0.15 WER=0.4667 tags=-
- noisy: `Accha ek kaam kro hamare yahan a kr order krdo 😜😂😂😂`
- gold:  `acha aik kaam karo hamaare yahan aa kar order kar do 😜 😂 😂 😂`
- pred:  `acha ek kaam karo hamare yahan a kar order kar do 😜😂`

**uci-03519** char_edits=8 CER=0.0825 WER=0.2778 tags=-
- noisy: `I love Lahore qalandars or ma agy bhi Lahore ko sport karo ga qk Lahore Lahore hai g`
- gold:  `i love lahore qalandars aur mein aage bhi lahore ko support karun ga kyunke lahore lahore hai jee`
- pred:  `i love lahore qalandars aur main aage bhi lahore ko sport karo ga kyunki lahore lahore hai ji`

**uci-15848** char_edits=8 CER=0.1538 WER=0.3333 tags=-
- noisy: `Mery buchu KY any ki dua kr dy wo mujhy ml jy`
- gold:  `mere bachon ke aane ki dua kar de woh mujhe mil jaye`
- pred:  `mere buchu ke any ki dua kar de woh mujhe ml jy`

**uci-17063** char_edits=8 CER=0.086 WER=0.3 tags=-
- noisy: `V,good.fixit walon k sath mil kar bhi kaam kren i think unka bhi aisa hi mission hay.`
- gold:  `very, good. fixit walon ke sath mil kar bhi kaam karen i think un ka bhi aisa hi mission hai.`
- pred:  `bhi,good.fixit walon ke sath mil kar bhi kaam karein i think unka bhi aisa hi mission hai.`

**uci-18960** char_edits=8 CER=0.1127 WER=0.3529 tags=-
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- pred:  `hai jo apn walk par gaa rahe the aur boys ke samne gaa diya tha in ne`

**uci-19313** char_edits=8 CER=0.3077 WER=0.4 tags=-
- noisy: `Dono he sab to waday.....`
- gold:  `donon hi sab to waade.....`
- pred:  `dono hi sab to waday.`

**uci-00373** char_edits=7 CER=0.2121 WER=0.5556 tags=-
- noisy: `Haha Razzaque bhai ko b😂😂😂😂`
- gold:  `haha razzaque bhai ko bhi 😂 😂 😂 😂`
- pred:  `haha razzaque bhai ko bhi😂`

**uci-01226** char_edits=7 CER=0.0722 WER=0.2222 tags=-
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- pred:  `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke taya abdur rasheed ka bohat barha hath hai`

**uci-02955** char_edits=7 CER=0.0805 WER=0.2 tags=-
- noisy: `1950 mein aap ko Aqwam-e-Mutehda mein Pakistan ka mustaqil numaiynda bana kar bheja gaya`
- gold:  `1950 mein aap ko aqwam muttahida mein pakistan ka mustaqil numainda bana kar bheja gaya`
- pred:  `1950 mein aap ko aqwam-e-mutehda mein pakistan ka mustaqil numaiynda bana kar bheja gaya`

**uci-05928** char_edits=7 CER=0.0875 WER=0.2941 tags=-
- noisy: `Nazm o zabt ke paband aur barob judge ke tor par un ki dhak beth chuki thi`
- gold:  `nazam wa zabt ke paband aur baroab judge ke taur par un ki dhaak baith chuki thi`
- pred:  `nazm o zabt ke paband aur barob judge ke tor par un ki dhak baith chuki thi`

**uci-12800** char_edits=7 CER=0.0795 WER=0.2353 tags=-
- noisy: `Wrong figures aur knsa teer mara ha kah do yeh b nun league ka happiness project ha`
- gold:  `wrong figures aur konsa teer mara hai ke do yeh bhi noon league ka happiness project hai`
- pred:  `wrong figures aur kaunsa teer mara hai kah do yeh bhi nun league ka happiness project ha`

**uci-02802** char_edits=6 CER=0.0909 WER=0.2143 tags=-
- noisy: `Aap ne Ayoub Khan ke mashal law ke khilaf bhi sada e haq buland ki`
- gold:  `aap ne ayoub khan ke martial law ke khilaaf bhi sada haq buland ki`
- pred:  `aap ne ayoub khan ke mashal law ke khilaf bhi sada e haq buland ki`

**uci-04722** char_edits=6 CER=0.2222 WER=0.7143 tags=-
- noisy: `Bari mehrabani ap ki 😉😉😜`
- gold:  `badi meherbani aap ki 😉 😉 😜`
- pred:  `bari mehrabani aap ki 😉😜`
