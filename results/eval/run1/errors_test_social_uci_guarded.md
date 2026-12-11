# Errors: test_social_uci / guarded

- rows: 186 · CER 0.0671 · WER 0.2322
- rows with any word error: 148
- share of all char edits from the worst 10 rows: **19.4%**; from the worst 10% (18 rows): **31.5%**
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
| missed | 175 | 163 | 12 | 0 | 0 |
| over_corrected | 58 | 36 | 7 | 15 | 0 |
| wrong_fix | 126 | 123 | 1 | 2 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 4× `kiya` → gold `kya` / pred `kiya`
- 3× `app` → gold `aap` / pred `app`
- 2× `sadgi` → gold `saadgi` / pred `sadgi`
- 2× `baz` → gold `baaz` / pred `baz`
- 2× `ek` → gold `aik` / pred `ek`
- 2× `tulba` → gold `talba` / pred `tulba`
- 2× `m` → gold `mein` / pred `m`
- 2× `bus` → gold `bas` / pred `bus`
- 2× `tu` → gold `to` / pred `tu`
- 2× `masha allah` → gold `mashallah` / pred `masha allah`
- 2× `lanat` → gold `laanat` / pred `lanat`
- 2× `main` → gold `mein` / pred `main`
- 1× `akhri` → gold `aakhri` / pred `akhri`
- 1× `barishon` → gold `baarishon` / pred `barishon`
- 1× `sa ath` → gold `sath` / pred `saath`
- 1× `baldyati` → gold `baldiyati` / pred `baldyati`
- 1× `salahiyaton` → gold `salahiton` / pred `salahiyaton`
- 1× `hath` → gold `haath` / pred `hath`
- 1× `sene` → gold `seene` / pred `sene`
- 1× `sort e` → gold `soorat` / pred `sort e`
- 1× `aza` → gold `azan` / pred `aza`
- 1× `tehat` → gold `tahat` / pred `tehat`
- 1× `hare` → gold `haray` / pred `hare`
- 1× `nateja` → gold `nateeja` / pred `nateja`
- 1× `kheel` → gold `khel` / pred `kheel`

### Top over_corrected (noisy → gold / pred)

- 4× `sher` → gold `sher` / pred `sheri`
- 3× `den` → gold `den` / pred `dein`
- 2× `too` → gold `too` / pred `to`
- 2× `sune` → gold `sune` / pred `suni`
- 2× `na` → gold `na` / pred `nahi`
- 1× `attaria` → gold `attaria` / pred `attaar`
- 1× `qadria` → gold `qadria` / pred `qadriya`
- 1× `imkaan` → gold `imkaan` / pred `imkan`
- 1× `iftitah` → gold `iftitah` / pred `afteeqah`
- 1× `hawale` → gold `hawale` / pred `hawalay`
- 1× `taya` → gold `taya` / pred `tayyar`
- 1× `abdur` → gold `abdur` / pred `abdul`
- 1× `chundrigar` → gold `chundrigar` / pred `chandragar`
- 1× `super` → gold `super` / pred `supar`
- 1× `hit` → gold `hit` / pred `hat`
- 1× `ayoub` → gold `ayoub` / pred `ayub`
- 1× `law` → gold `law` / pred `leh`
- 1× `saadgi` → gold `saadgi` / pred `sadgi`
- 1× `pa k` → gold `pak` / pred `pa ke`
- 1× `gharz` → gold `gharz` / pred `gharon`
- 1× `kya` → gold `kya` / pred `kiya`
- 1× `ki` → gold `ki` / pred `ki maro`
- 1× `khole` → gold `khole` / pred `khule`
- 1× `apne` → gold `apne` / pred `aap ne`
- 1× `ul mulk` → gold `ul mulk` / pred `alalmi`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 2× `k` → gold `ke` / pred `ka`
- 2× `kamiyab` → gold `kamyaab` / pred `kamyab`
- 2× `apko` → gold `aap ko` / pred `aapko`
- 2× `cahlakiyan` → gold `chalakiyan` / pred `chalakkiye`
- 2× `apki` → gold `aap ki` / pred `aapki`
- 2× `kren` → gold `karen` / pred `karein`
- 1× `ashray` → gold `ashre` / pred `ashrae`
- 1× `josh o` → gold `josh` / pred `joosh`
- 1× `karengy` → gold `karenge` / pred `karengye`
- 1× `ittafaq` → gold `ittefaq` / pred `ittfaq`
- 1× `wakeel` → gold `vakeel` / pred `waqalat`
- 1× `howae` → gold `huye` / pred `hue`
- 1× `e mutehda` → gold `muttahida` / pred `e mutahida`
- 1× `numaiynda` → gold `numainda` / pred `numaindah`
- 1× `apna en` → gold `apnayen` / pred `apna in`
- 1× `lhenga` → gold `lehnga` / pred `lehenga`
- 1× `pakistanies` → gold `pakistanis` / pred `pakistaniies`
- 1× `or` → gold `mein` / pred `main`
- 1× `qk` → gold `kyunke` / pred `ky`
- 1× `g` → gold `jee` / pred `ji`
- 1× `nokri` → gold `naukri` / pred `nakri`
- 1× `q tme` → gold `kyun tumhein` / pred `qtm`
- 1× `na` → gold `na jee` / pred `naa`
- 1× `g na` → gold `na` / pred `ga na`

## Worst 25 rows (by char edits)

**uci-10337** char_edits=16 CER=0.1569 WER=0.4706 tags=- guard=ok
- noisy: `Ap humesah mera sath cahlakiyan krty hain....zayada cahlakiyan na kiya kry meray sath ap sub log...`
- gold:  `aap hamesha mera sath chalakiyan karte hain.... zyada chalakiyan na kya karen mere sath aap sab log...`
- pred:  `aap hamesha mera sath chalakkiye karate hain. zyada chalakkiye nahi kiya kare mere sath aap sab log.`

**uci-15129** char_edits=15 CER=0.1471 WER=0.4118 tags=- guard=ok
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- pred:  `khobrorat andaz sedha dil mein uterti hai baat allah pak inharn ajar ataa farmeen aur hamne hidayat`

**uci-09708** char_edits=14 CER=0.1556 WER=0.4706 tags=- guard=ok
- noisy: `Zabardast. Aor baz ghaddar to is kiliy hokomat aati hi wazarat diniy ki batiy karti hai`
- gold:  `zabardast. aur baaz ghadar to is ke liye hukumat aati hi vazarat dene ki baatein karti hai`
- pred:  `zabardast. aor baz ghadar to is kiliy hokomat aati hi wazarat diniy ki batyi karti hai`

**uci-06671** char_edits=13 CER=0.197 WER=0.3333 tags=- guard=ok
- noisy: `Is tarane mein Fida Shahjahan Pori aur Naeem Hashmi ne muavnat ki`
- gold:  `is tarane mein fida shahjahan pori aur naeem hashmi ne muawanat ki`
- pred:  `is tareenay mein fida shahjahan padi aur nayeem hashmi ne mavniyat ki`

**uci-07921** char_edits=13 CER=0.1354 WER=0.3182 tags=- guard=ok
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- pred:  `5 lakh? tabah 1000 m bhi bare.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-06368** char_edits=12 CER=0.1379 WER=0.2941 tags=- guard=ok
- noisy: `1954 mein in ki shadi Makhdoom ul Mulk Syed Ghulam Meeran Shah ki sahabzadi ke sath hui`
- gold:  `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahibzadi ke sath hui`
- pred:  `1954 mein in ki shadi makhdoom alalmi syed ghulam mirza shaah ki sahabzadi ke sath hui`

**uci-03519** char_edits=11 CER=0.1134 WER=0.2778 tags=- guard=ok
- noisy: `I love Lahore qalandars or ma agy bhi Lahore ko sport karo ga qk Lahore Lahore hai g`
- gold:  `i love lahore qalandars aur mein aage bhi lahore ko support karun ga kyunke lahore lahore hai jee`
- pred:  `i love lahore qalandars aur main aage bhi lahore ko sport karo ga ky lahore lahore hai ji`

**uci-04204** char_edits=11 CER=0.0965 WER=0.3529 tags=- guard=ok
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- pred:  `kashti chalti nahi chalani parti hai, wah wah wah wah larki phansti nahi phnsani parti hai. hahahahahaha.`

**uci-10356** char_edits=11 CER=0.1964 WER=0.5 tags=- guard=ok
- noisy: `Sun lyyy juch to khila dy behlgairtaaa😂 Hamesha khata hi ha`
- gold:  `sun lo kuch to khila de beghairat 😂 hamesha khata hi hai`
- pred:  `sun liye juch to khila de behlgairtaa😂 hamesha khatahhi hai`

**uci-11514** char_edits=11 CER=0.1089 WER=0.3333 tags=- guard=ok
- noisy: `Dehshatgardi Ka Shikar Afrad K Ahlay Khana Or Eid K Roz Apnay Faraiz Nibhany Walo Ku Yaad Rakhiay`
- gold:  `dehshatgardi ka shikaar afraad ke ahle khana aur eid ke roz apne faraiz nibhane walon ko yaad rakhiye`
- pred:  `dehsathgar ka shikaar afrad ke ahle khanah aur eid ke roz apne faraiz nibhany walo kyun yaad rakhiye`

**uci-15487** char_edits=11 CER=0.117 WER=0.2353 tags=- guard=ok
- noisy: `Queen Elizabeth got no chill...Wifi ka password and ghar kiraye pe de dete was too hilarious`
- gold:  `queen elizabeth got no chill... wifi ka password and ghar kiraaye pe de dete was too hilarious`
- pred:  `queen elizabeth got no chill. wifi ka password and ghar kare diye pe de dete was to hilarious`

**uci-03930** char_edits=10 CER=0.2703 WER=0.2857 tags=- guard=ok
- noisy: `Q tme kis k sath bharwana h`
- gold:  `kyun tumhein kis ke sath bharwana hai`
- pred:  `qtm kis ke sath bharwana hai`

**uci-05884** char_edits=10 CER=0.084 WER=0.2273 tags=- guard=ok
- noisy: `20 August 1971 baroze Friday ko T – 33 Trainer Jet Tayyarey mein bethe hue control tower se unhe pehli clearance mili`
- gold:  `20 august 1971 baroz friday ko t – 33 trainer jet tayyare mein baithe huye control tower se unhein pehli clearance mili`
- pred:  `20 august 1971 baroze - friday ko t - 33 trainer jet taayirey mein bethe huye control tower se unhein pehli clearance mili`

**uci-10854** char_edits=10 CER=0.122 WER=0.3571 tags=- guard=ok
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- pred:  `pakistan ke 2 elaqe sahewal aur camelpor tamboco paida karne ke liye mash ho he`

**uci-13707** char_edits=10 CER=0.125 WER=0.4118 tags=- guard=ok
- noisy: `Ksm se yr sir shahid ko ek br yeh bt bolne ki khuwaish he reh gae h`
- gold:  `kasam se yaar sir shahid ko aik baar yeh baat bolnay ki khwahish hi reh gayi hai`
- pred:  `kasham se yaar sir shahid ko ek bar yeh baat bolne ki khwaisi hai reh gaye hai`

**uci-19229** char_edits=10 CER=0.1149 WER=0.3529 tags=- guard=ok
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- pred:  `hmm jab likes chahiye nayin toh video pe video banate hai aur request karte hai ke like us`

**uci-05046** char_edits=9 CER=0.15 WER=0.6 tags=- guard=ok
- noisy: `Accha ek kaam kro hamare yahan a kr order krdo 😜😂😂😂`
- gold:  `acha aik kaam karo hamaare yahan aa kar order kar do 😜 😂 😂 😂`
- pred:  `acha ek kaam karo hamare yahan a kar order krdo 😜😂😂😂`

**uci-15493** char_edits=9 CER=0.1731 WER=0.3 tags=- guard=ok
- noisy: `Meghan kal se wifi password mang Rae Hain,THE EFF`
- gold:  `meghan kal se wifi password maang rahi hain, the eff`
- pred:  `meghan kal se wifi password change reh gaya hain, the eff`

**uci-16619** char_edits=9 CER=0.45 WER=0.5 tags=- guard=ok
- noisy: `ap khose raho amane`
- gold:  `aap khush raho ameen`
- pred:  `aap kisose raho amane`

**uci-18960** char_edits=9 CER=0.1268 WER=0.4118 tags=- guard=ok
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- pred:  `haa jo apn walk par gaara rahe the aur boys ke samne gaadiya tha in ne`

**uci-02802** char_edits=8 CER=0.1212 WER=0.2857 tags=- guard=ok
- noisy: `Aap ne Ayoub Khan ke mashal law ke khilaf bhi sada e haq buland ki`
- gold:  `aap ne ayoub khan ke martial law ke khilaaf bhi sada haq buland ki`
- pred:  `aap ne ayub khan ke mashal leh ke khilaaf bhi sada e haq buland ki`

**uci-02955** char_edits=8 CER=0.092 WER=0.3333 tags=- guard=ok
- noisy: `1950 mein aap ko Aqwam-e-Mutehda mein Pakistan ka mustaqil numaiynda bana kar bheja gaya`
- gold:  `1950 mein aap ko aqwam muttahida mein pakistan ka mustaqil numainda bana kar bheja gaya`
- pred:  `1950 mein aap ko aqwam - - e mutahida mein pakistan ka mustaqil numaindah bana kar bheja gaya`

**uci-04386** char_edits=8 CER=0.1067 WER=0.3 tags=- guard=ok
- noisy: `Qasm se Chlo na time nikalo So that we can do in what we r best 😂😂😂😂`
- gold:  `kasam se chalo na time nikalo so that we can do in what we are best 😂 😂 😂 😂`
- pred:  `qism se chalo na time nikalo so that we can do in what we r best 😂😂😂😂`

**uci-04722** char_edits=8 CER=0.2963 WER=0.5714 tags=- guard=ok
- noisy: `Bari mehrabani ap ki 😉😉😜`
- gold:  `badi meherbani aap ki 😉 😉 😜`
- pred:  `badi meerabani aap ki 😜😊 maro`

**uci-19939** char_edits=8 CER=0.1053 WER=0.25 tags=- guard=ok
- noisy: `Bss ehsay hi kisi ko support karnay nahi lag jaya karo bajaye usko jannay ke .`
- gold:  `bas aise hi kisi ko support karne nahi lag jaya karo bajaye us ko jaanne ke.`
- pred:  `bas ehsay hi kisi ko support karne nahi lag jaya karo bajaye usko jaane ke.`

## vs rules: 49 rows better, 59 rows worse, 78 equal

### Largest regressions vs rules (top 25)

**uci-06368** +11 char edits
- noisy: `1954 mein in ki shadi Makhdoom ul Mulk Syed Ghulam Meeran Shah ki sahabzadi ke sath hui`
- gold:  `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahibzadi ke sath hui`
- rules: `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahabzadi ke sath hui`
- guarded: `1954 mein in ki shadi makhdoom alalmi syed ghulam mirza shaah ki sahabzadi ke sath hui`

**uci-06671** +10 char edits
- noisy: `Is tarane mein Fida Shahjahan Pori aur Naeem Hashmi ne muavnat ki`
- gold:  `is tarane mein fida shahjahan pori aur naeem hashmi ne muawanat ki`
- rules: `is tarane mein fida shahjahan poori aur naeem hashmi ne muavnat ki`
- guarded: `is tareenay mein fida shahjahan padi aur nayeem hashmi ne mavniyat ki`

**uci-05884** +7 char edits
- noisy: `20 August 1971 baroze Friday ko T – 33 Trainer Jet Tayyarey mein bethe hue control tower se unhe pehli clearance mili`
- gold:  `20 august 1971 baroz friday ko t – 33 trainer jet tayyare mein baithe huye control tower se unhein pehli clearance mili`
- rules: `20 august 1971 baroze friday ko t – 33 trainer jet tayyarey mein baithe hue control tower se unhein pehli clearance mili`
- guarded: `20 august 1971 baroze - friday ko t - 33 trainer jet taayirey mein bethe huye control tower se unhein pehli clearance mili`

**uci-15487** +7 char edits
- noisy: `Queen Elizabeth got no chill...Wifi ka password and ghar kiraye pe de dete was too hilarious`
- gold:  `queen elizabeth got no chill... wifi ka password and ghar kiraaye pe de dete was too hilarious`
- rules: `queen elizabeth got no chill. wifi ka password and ghar kiraye pe de dete was to hilarious`
- guarded: `queen elizabeth got no chill. wifi ka password and ghar kare diye pe de dete was to hilarious`

**uci-03930** +6 char edits
- noisy: `Q tme kis k sath bharwana h`
- gold:  `kyun tumhein kis ke sath bharwana hai`
- rules: `kyun tme kis ke sath bharwana hai`
- guarded: `qtm kis ke sath bharwana hai`

**uci-12164** +5 char edits
- noisy: `Taqseem Hind ke bad Saghar Siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- gold:  `taqseem hind ke baad saghar siddiqui sher likhta tha, sher parhta tha, sher khata tha aur sher hi peeta tha`
- rules: `taqseem hind ke baad saghar siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- guarded: `taqseem hind ke baad saghar siddiqui sheri likhta tha, sheri pharhta tha, sheri khataa tha aur sheri hi peta tha`

**uci-15493** +5 char edits
- noisy: `Meghan kal se wifi password mang Rae Hain,THE EFF`
- gold:  `meghan kal se wifi password maang rahi hain, the eff`
- rules: `meghan kal se wifi password mang rae hain,the eff`
- guarded: `meghan kal se wifi password change reh gaya hain, the eff`

**uci-00448** +4 char edits
- noisy: `Agreed with attaria qadria`
- gold:  `agreed with attaria qadria`
- rules: `agreed with attaria qadria`
- guarded: `agreed with attaar qadriya`

**uci-00913** +4 char edits
- noisy: `Lahore Allama Iqbal Airport Per Instrumental Landing System Ka Iftitah`
- gold:  `lahore allama iqbal airport par instrumental landing system ka iftitah`
- rules: `lahore allama iqbal airport par instrumental landing system ka iftitah`
- guarded: `lahore allama iqbal airport par instrumental landing system ka afteeqah`

**uci-10521** +4 char edits
- noisy: `Mera matlab hai tu na ayi bus kabhi milnay`
- gold:  `mera matlab hai tu na aayi bas kabhi milnay`
- rules: `mera matlab hai tu na aayi bus kabhi milnay`
- guarded: `mera matlab hai tu nahi aayi bus kabhi milne`

**uci-10854** +4 char edits
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- rules: `pakistan ke 2 elaqe sahewal aur camelpor tambaco paida karne ke liye mash hor hai`
- guarded: `pakistan ke 2 elaqe sahewal aur camelpor tamboco paida karne ke liye mash ho he`

**uci-15129** +4 char edits
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- rules: `khobrorat andaz seedha dil mein uterti hai baat allah pak inhrn ajar atta frmaen aur hamein hidayat`
- guarded: `khobrorat andaz sedha dil mein uterti hai baat allah pak inharn ajar ataa farmeen aur hamne hidayat`

**uci-02361** +3 char edits
- noisy: `In ke walid aik kamiyab wakeel the`
- gold:  `in ke walid aik kamyaab vakeel thay`
- rules: `in ke walid aik kamyab wakeel the`
- guarded: `in ke walid aik kamyab waqalat thay`

**uci-03519** +3 char edits
- noisy: `I love Lahore qalandars or ma agy bhi Lahore ko sport karo ga qk Lahore Lahore hai g`
- gold:  `i love lahore qalandars aur mein aage bhi lahore ko support karun ga kyunke lahore lahore hai jee`
- rules: `i love lahore qalandars aur main aage bhi lahore ko sport karo ga kyunki lahore lahore hai ji`
- guarded: `i love lahore qalandars aur main aage bhi lahore ko sport karo ga ky lahore lahore hai ji`

**uci-03786** +3 char edits
- noisy: `Mehnat mazdoori hotel mein nokri, truck driving, gharz zinda rehne ke liye inho ne kya kuch nahi kiya`
- gold:  `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rahne ke liye inhon ne kya kuch nahi kya`
- rules: `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rehne ke liye inhon ne kya kuch nahi kiya`
- guarded: `mehnat mazdoori hotel mein nakri, truck driving, gharon zinda rahne ke liye inhon ne kiya kuch nahi kiya`

**uci-07921** +3 char edits
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- rules: `5 lakh? toba 1000 m bhi bure.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`
- guarded: `5 lakh? tabah 1000 m bhi bare.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-08477** +3 char edits
- noisy: `Ja yr soja to`
- gold:  `ja yaar so ja to`
- rules: `ja yaar soja to`
- guarded: `jaar soja to`

**uci-16619** +3 char edits
- noisy: `ap khose raho amane`
- gold:  `aap khush raho ameen`
- rules: `aap khose raho amane`
- guarded: `aap kisose raho amane`

**uci-18087** +3 char edits
- noisy: `Usnay saaray jalsay attend kiye`
- gold:  `usne saare jalsay attend kiye`
- rules: `usne saare jalsay attend kiye`
- guarded: `usne saray jalsay attend kiye`

**uci-01773** +2 char edits
- noisy: `bad aza is program ke tehat I Chundrigar ne aeham khidmaat anjaam den`
- gold:  `baad azan is program ke tahat i chundrigar ne aham khidmaat anjaam den`
- rules: `baad aza is program ke tehat i chundrigar ne aham khidmaat anjaam dein`
- guarded: `baad aza is program ke tehat i chandragar ne aham khidmaat anjaam dein`

**uci-02437** +2 char edits
- noisy: `Is kheel ke sare geet super hit howae aur is ke sath hi kamyabi ne un ke qadam chomme`
- gold:  `is khel ke saare geet super hit huye aur is ke sath hi kamyabi ne un ke qadam choome`
- rules: `is kheel ke saare geet super hit hue aur is ke sath hi kamyabi ne un ke qadam chomme`
- guarded: `is kheel ke saare geet supar hat hue aur is ke sath hi kamyabi ne un ke qadam chomme`

**uci-02802** +2 char edits
- noisy: `Aap ne Ayoub Khan ke mashal law ke khilaf bhi sada e haq buland ki`
- gold:  `aap ne ayoub khan ke martial law ke khilaaf bhi sada haq buland ki`
- rules: `aap ne ayoub khan ke mashal law ke khilaf bhi sada e haq buland ki`
- guarded: `aap ne ayub khan ke mashal leh ke khilaaf bhi sada e haq buland ki`

**uci-04000** +2 char edits
- noisy: `Na g na tumhri baat hu rhe hn`
- gold:  `na jee na tumhari baat ho rahe hain`
- rules: `na ji na tumhri baat hoon rahe hain`
- guarded: `naa ga na tumhri baat hoon rahe hain`

**uci-04722** +2 char edits
- noisy: `Bari mehrabani ap ki 😉😉😜`
- gold:  `badi meherbani aap ki 😉 😉 😜`
- rules: `bari mehrabani aap ki 😉😜`
- guarded: `badi meerabani aap ki 😜😊 maro`

**uci-10236** +2 char edits
- noisy: `Bat ye hai ke koi sune na sune me to boln g`
- gold:  `baat yeh hai ke koi sune na sune mein to bolun gi`
- rules: `baat yeh hai ke koi sune na sune mein to boln ji`
- guarded: `baat yeh hai ke koi suni na suni mein to boln ge`
