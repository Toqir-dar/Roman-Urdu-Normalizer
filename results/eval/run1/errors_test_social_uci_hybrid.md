# Errors: test_social_uci / hybrid

- rows: 186 · CER 0.0621 · WER 0.2197
- rows with any word error: 148
- share of all char edits from the worst 10 rows: **20.6%**; from the worst 10% (18 rows): **32.2%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 1 | 0.7% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 196 | 184 | 12 | 0 | 0 |
| over_corrected | 39 | 24 | 3 | 12 | 0 |
| wrong_fix | 106 | 102 | 2 | 2 | 0 |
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
- 2× `baz` → gold `baaz` / pred `baz`
- 2× `bari` → gold `badi` / pred `bari`
- 2× `ek` → gold `aik` / pred `ek`
- 2× `a` → gold `aa` / pred `a`
- 2× `tulba` → gold `talba` / pred `tulba`
- 2× `shamil` → gold `shaamil` / pred `shamil`
- 2× `m` → gold `mein` / pred `m`
- 2× `bus` → gold `bas` / pred `bus`
- 2× `tu` → gold `to` / pred `tu`
- 2× `masha allah` → gold `mashallah` / pred `masha allah`
- 2× `lanat` → gold `laanat` / pred `lanat`
- 1× `akhri` → gold `aakhri` / pred `akhri`
- 1× `barishon` → gold `baarishon` / pred `barishon`
- 1× `sa ath` → gold `sath` / pred `sa ath`
- 1× `sahii` → gold `sahi` / pred `sahii`
- 1× `baldyati` → gold `baldiyati` / pred `baldyati`
- 1× `kharosh` → gold `wa kharosh` / pred `kharosh`
- 1× `haqiqat` → gold `haqeeqat` / pred `haqiqat`
- 1× `mehsoos` → gold `mahsoos` / pred `mehsoos`

### Top over_corrected (noisy → gold / pred)

- 4× `sher` → gold `sher` / pred `sheri`
- 3× `den` → gold `den` / pred `dein`
- 2× `too` → gold `too` / pred `to`
- 2× `sune` → gold `sune` / pred `suni`
- 1× `attaria` → gold `attaria` / pred `attaar`
- 1× `qadria` → gold `qadria` / pred `qadriya`
- 1× `taya` → gold `taya` / pred `tayyar`
- 1× `abdur` → gold `abdur` / pred `abdul`
- 1× `ayoub` → gold `ayoub` / pred `ayub`
- 1× `saadgi` → gold `saadgi` / pred `sadgi`
- 1× `pa k` → gold `pak` / pred `pa ke`
- 1× `gharz` → gold `gharz` / pred `gharon`
- 1× `khole` → gold `khole` / pred `khule`
- 1× `shah` → gold `shah` / pred `shaah`
- 1× `bi` → gold `bi` / pred `bhi`
- 1× `mehman` → gold `mehman` / pred `mahmno`
- 1× `pori` → gold `pori` / pred `poori`
- 1× `naeem` → gold `naeem` / pred `nayeem`
- 1× `sylvester` → gold `sylvester` / pred `silvester`
- 1× `toba` → gold `toba` / pred `tabah`
- 1× `milnay` → gold `milnay` / pred `milne`
- 1× `nashiston` → gold `nashiston` / pred `nashidon`
- 1× `orangi` → gold `orangi` / pred `aurangi`
- 1× `dehshatgardi` → gold `dehshatgardi` / pred `dehsathgar`
- 1× `khana` → gold `khana` / pred `khanah`

### Top wrong_fix (noisy → gold / pred)

- 3× `walay` → gold `waale` / pred `wale`
- 2× `kamiyab` → gold `kamyaab` / pred `kamyab`
- 2× `apko` → gold `aap ko` / pred `aapko`
- 2× `cahlakiyan` → gold `chalakiyan` / pred `chalakkiye`
- 2× `apki` → gold `aap ki` / pred `aapki`
- 2× `kren` → gold `karen` / pred `karein`
- 2× `ly` → gold `liye` / pred `le`
- 1× `ashray` → gold `ashre` / pred `ashrae`
- 1× `josh o` → gold `josh` / pred `joosh o`
- 1× `karengy` → gold `karenge` / pred `karengye`
- 1× `jila` → gold `jala` / pred `zilla`
- 1× `ittafaq` → gold `ittefaq` / pred `ittfaq`
- 1× `howae` → gold `huye` / pred `hue`
- 1× `e mutehda` → gold `muttahida` / pred `e mutahida`
- 1× `numaiynda` → gold `numainda` / pred `numaindah`
- 1× `apna en` → gold `apnayen` / pred `apna in`
- 1× `lhenga` → gold `lehnga` / pred `lehenga`
- 1× `pakistanies` → gold `pakistanis` / pred `pakistaniies`
- 1× `or` → gold `mein` / pred `main`
- 1× `qk` → gold `kyunke` / pred `kyunki`
- 1× `g` → gold `jee` / pred `ji`
- 1× `na` → gold `jee` / pred `ji`
- 1× `hu` → gold `ho` / pred `hoon`
- 1× `neechay` → gold `niche` / pred `neeche`
- 1× `qasm` → gold `kasam` / pred `qism`

## Worst 25 rows (by char edits)

**uci-19229** char_edits=21 CER=0.2414 WER=0.4706 tags=-
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- pred:  `hmmm jab likes chahiye nayin toh video pe video banate hey or request karte hey ke like us`
- llm:   `hmm jab likes chahiye nayin toh video pe video banate hai aur request karte hai ke like us`

**uci-09708** char_edits=14 CER=0.1556 WER=0.4706 tags=-
- noisy: `Zabardast. Aor baz ghaddar to is kiliy hokomat aati hi wazarat diniy ki batiy karti hai`
- gold:  `zabardast. aur baaz ghadar to is ke liye hukumat aati hi vazarat dene ki baatein karti hai`
- pred:  `zabardast. aor baz ghadar to is kiliy hokomat aati hi wazarat diniy ki batyi karti hai`

**uci-07921** char_edits=13 CER=0.1354 WER=0.3182 tags=-
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- pred:  `5 lakh? tabah 1000 m bhi bare.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-10337** char_edits=13 CER=0.1275 WER=0.3529 tags=-
- noisy: `Ap humesah mera sath cahlakiyan krty hain....zayada cahlakiyan na kiya kry meray sath ap sub log...`
- gold:  `aap hamesha mera sath chalakiyan karte hain.... zyada chalakiyan na kya karen mere sath aap sab log...`
- pred:  `aap hamesha mera sath chalakkiye karte hain. zyada chalakkiye na kiya kare mere sath aap sab log.`
- llm:   `aap hamesha mera sath chalakkiye karate hain. zyada chalakkiye nahi kiya kare mere sath aap sab log.`

**uci-04204** char_edits=11 CER=0.0965 WER=0.3529 tags=-
- noisy: `Kashti Chalti Nhe Chalani Parti hy,,,, wah wah wah wah LARKI Phansti Nhe Phnsani parti hy.... hahahahahaha...`
- gold:  `kushti chalti nahi chalani parti hai,,,, wah wah wah wah ladki phansti nahi phansani parti hai.... hahahahahaha...`
- pred:  `kashti chalti nahi chalani parti hai, wah wah wah wah larki phansti nahi phnsani parti hai. hahahahahaha.`

**uci-04386** char_edits=11 CER=0.1467 WER=0.25 tags=-
- noisy: `Qasm se Chlo na time nikalo So that we can do in what we r best 😂😂😂😂`
- gold:  `kasam se chalo na time nikalo so that we can do in what we are best 😂 😂 😂 😂`
- pred:  `qism se chalo na time nikalo so that we can do in what we r best 😂`
- llm:   `qism se chalo na time nikalo so that we can do in what we r best 😂😂😂😂`

**uci-11514** char_edits=11 CER=0.1089 WER=0.3333 tags=-
- noisy: `Dehshatgardi Ka Shikar Afrad K Ahlay Khana Or Eid K Roz Apnay Faraiz Nibhany Walo Ku Yaad Rakhiay`
- gold:  `dehshatgardi ka shikaar afraad ke ahle khana aur eid ke roz apne faraiz nibhane walon ko yaad rakhiye`
- pred:  `dehsathgar ka shikaar afrad ke ahle khanah aur eid ke roz apne faraiz nibhany walo kyun yaad rakhiye`

**uci-15129** char_edits=11 CER=0.1078 WER=0.2941 tags=-
- noisy: `Khobrorat andaz Sedha dil men uterti hy bat Allah pak inhrn ajar atta frmaen or hmen hidayat`
- gold:  `khoobsurat andaz seedha dil mein utarti hai baat allah pak inhein ajar ata farmayen aur hamein hidayat`
- pred:  `khobrorat andaz seedha dil mein uterti hai baat allah pak inharn ajar ataa farmeen aur hamein hidayat`
- llm:   `khobrorat andaz sedha dil mein uterti hai baat allah pak inharn ajar ataa farmeen aur hamne hidayat`

**uci-01226** char_edits=10 CER=0.1031 WER=0.3333 tags=-
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- pred:  `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke tayyar abdul rasheed ka bohat barha hath hai`
- llm:   `rashid minhas ki salahiyaton ko jala bakhshne mein in ke tayyar abdul rasheed ka bohat bara hath hai`

**uci-10356** char_edits=10 CER=0.1786 WER=0.3333 tags=-
- noisy: `Sun lyyy juch to khila dy behlgairtaaa😂 Hamesha khata hi ha`
- gold:  `sun lo kuch to khila de beghairat 😂 hamesha khata hi hai`
- pred:  `sun liye juch to khila de behlgairtaa😂 hamesha khata hi hai`
- llm:   `sun liye juch to khila de behlgairtaa😂 hamesha khatahhi hai`

**uci-18960** char_edits=10 CER=0.1408 WER=0.3529 tags=-
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- pred:  `hai jo apn walk par gaara rahe the aur boys ke samne gaa diya tha in ne`
- llm:   `haa jo apn walk par gaara rahe the aur boys ke samne gaadiya tha in ne`

**uci-19939** char_edits=10 CER=0.1316 WER=0.25 tags=-
- noisy: `Bss ehsay hi kisi ko support karnay nahi lag jaya karo bajaye usko jannay ke .`
- gold:  `bas aise hi kisi ko support karne nahi lag jaya karo bajaye us ko jaanne ke.`
- pred:  `bas ehsay hi kisi ko support karne nahi lag jaya karo bajaye usko jannay ke.`
- llm:   `bas ehsay hi kisi ko support karne nahi lag jaya karo bajaye usko jaane ke.`

**uci-05046** char_edits=9 CER=0.15 WER=0.4667 tags=-
- noisy: `Accha ek kaam kro hamare yahan a kr order krdo 😜😂😂😂`
- gold:  `acha aik kaam karo hamaare yahan aa kar order kar do 😜 😂 😂 😂`
- pred:  `acha ek kaam karo hamare yahan a kar order kar do 😜😂`
- llm:   `acha ek kaam karo hamare yahan a kar order krdo 😜😂😂😂`

**uci-16619** char_edits=9 CER=0.45 WER=0.5 tags=-
- noisy: `ap khose raho amane`
- gold:  `aap khush raho ameen`
- pred:  `aap kisose raho amane`

**uci-03519** char_edits=8 CER=0.0825 WER=0.2778 tags=-
- noisy: `I love Lahore qalandars or ma agy bhi Lahore ko sport karo ga qk Lahore Lahore hai g`
- gold:  `i love lahore qalandars aur mein aage bhi lahore ko support karun ga kyunke lahore lahore hai jee`
- pred:  `i love lahore qalandars aur main aage bhi lahore ko sport karo ga kyunki lahore lahore hai ji`
- llm:   `i love lahore qalandars aur main aage bhi lahore ko sport karo ga ky lahore lahore hai ji`

**uci-10854** char_edits=8 CER=0.0976 WER=0.2857 tags=-
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- pred:  `pakistan ke 2 elaqe sahewal aur camelpor tamboco paida karne ke liye mash ho hai`
- llm:   `pakistan ke 2 elaqe sahewal aur camelpor tamboco paida karne ke liye mash ho he`

**uci-13707** char_edits=8 CER=0.1 WER=0.2941 tags=-
- noisy: `Ksm se yr sir shahid ko ek br yeh bt bolne ki khuwaish he reh gae h`
- gold:  `kasam se yaar sir shahid ko aik baar yeh baat bolnay ki khwahish hi reh gayi hai`
- pred:  `kasham se yaar sir shahid ko ek bar yeh baat bolne ki khwaisi hi reh gayi hai`
- llm:   `kasham se yaar sir shahid ko ek bar yeh baat bolne ki khwaisi hai reh gaye hai`

**uci-17063** char_edits=8 CER=0.086 WER=0.3 tags=-
- noisy: `V,good.fixit walon k sath mil kar bhi kaam kren i think unka bhi aisa hi mission hay.`
- gold:  `very, good. fixit walon ke sath mil kar bhi kaam karen i think un ka bhi aisa hi mission hai.`
- pred:  `bhi,good.fixit walon ke sath mil kar bhi kaam karein i think unka bhi aisa hi mission hai.`
- llm:   `v,good.fixit walon ke sath mil kar bhi kaam karein i think unka bhi aisa hi mission hai.`

**uci-00373** char_edits=7 CER=0.2121 WER=0.5556 tags=-
- noisy: `Haha Razzaque bhai ko b😂😂😂😂`
- gold:  `haha razzaque bhai ko bhi 😂 😂 😂 😂`
- pred:  `haha razzaque bhai ko bhi😂`
- llm:   `haha razzaque bhai ko bhi 😂😂😂😂`

**uci-05928** char_edits=7 CER=0.0875 WER=0.2941 tags=-
- noisy: `Nazm o zabt ke paband aur barob judge ke tor par un ki dhak beth chuki thi`
- gold:  `nazam wa zabt ke paband aur baroab judge ke taur par un ki dhaak baith chuki thi`
- pred:  `nazam o zabat ke paband aur barob judge ke tor par un ki dhak baith chuki thi`
- llm:   `nazam wa zabat ke paband aur barob judge ke taur par un ki dhak baith chuki thi`

**uci-06671** char_edits=7 CER=0.1061 WER=0.25 tags=-
- noisy: `Is tarane mein Fida Shahjahan Pori aur Naeem Hashmi ne muavnat ki`
- gold:  `is tarane mein fida shahjahan pori aur naeem hashmi ne muawanat ki`
- pred:  `is tarane mein fida shahjahan poori aur nayeem hashmi ne mavniyat ki`
- llm:   `is tareenay mein fida shahjahan padi aur nayeem hashmi ne mavniyat ki`

**uci-06830** char_edits=7 CER=0.0667 WER=0.1905 tags=-
- noisy: `Mujhe puchna tha friends ap ne yeh watch buy ki to kitne din me apko receive hoi plz bata den...`
- gold:  `mujhe poochna tha friends aap ne yeh watch buy ki to kitne din mein aap ko receive hui please bata den...`
- pred:  `mujhe pichana tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`

**uci-11734** char_edits=7 CER=0.0609 WER=0.2381 tags=-
- noisy: `England meinkhelne ka wasi tajurba aur all rounder hone ke bawajud phele world cup ke squad mein shamil na the`
- gold:  `england mein khelne ka wasee tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shaamil na thay`
- pred:  `england main khelna ka wasi tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shamil na the`
- llm:   `england main khelna ka wasi tajurba aur all rounder hone ke bawajood pehle world cup ke squad mein shaamil na thay`

**uci-12164** char_edits=7 CER=0.0654 WER=0.35 tags=-
- noisy: `Taqseem Hind ke bad Saghar Siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- gold:  `taqseem hind ke baad saghar siddiqui sher likhta tha, sher parhta tha, sher khata tha aur sher hi peeta tha`
- pred:  `taqseem hind ke baad saghar siddiqui sheri likhta tha, sheri pharhta tha, sheri khataa tha aur sheri hi peta tha`

**uci-02802** char_edits=6 CER=0.0909 WER=0.2143 tags=-
- noisy: `Aap ne Ayoub Khan ke mashal law ke khilaf bhi sada e haq buland ki`
- gold:  `aap ne ayoub khan ke martial law ke khilaaf bhi sada haq buland ki`
- pred:  `aap ne ayub khan ke mashal law ke khilaaf bhi sada e haq buland ki`
- llm:   `aap ne ayub khan ke mashal leh ke khilaaf bhi sada e haq buland ki`

## vs rules: 37 rows better, 32 rows worse, 117 equal

### Largest regressions vs rules (top 25)

**uci-19229** +8 char edits
- noisy: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- gold:  `hmm jab likes chahiyen to video pe video banatay hain aur request karte hain ke like us`
- rules: `hmmm jb likes chahiyen toh video pe video bnatey hey or request karte hey ke like us`
- hybrid: `hmmm jab likes chahiye nayin toh video pe video banate hey or request karte hey ke like us`

**uci-12164** +5 char edits
- noisy: `Taqseem Hind ke bad Saghar Siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- gold:  `taqseem hind ke baad saghar siddiqui sher likhta tha, sher parhta tha, sher khata tha aur sher hi peeta tha`
- rules: `taqseem hind ke baad saghar siddiqui sher likhta tha, sher pharhta tha, sher khata tha aur sher hi peta tha`
- hybrid: `taqseem hind ke baad saghar siddiqui sheri likhta tha, sheri pharhta tha, sheri khataa tha aur sheri hi peta tha`

**uci-00448** +4 char edits
- noisy: `Agreed with attaria qadria`
- gold:  `agreed with attaria qadria`
- rules: `agreed with attaria qadria`
- hybrid: `agreed with attaar qadriya`

**uci-06671** +4 char edits
- noisy: `Is tarane mein Fida Shahjahan Pori aur Naeem Hashmi ne muavnat ki`
- gold:  `is tarane mein fida shahjahan pori aur naeem hashmi ne muawanat ki`
- rules: `is tarane mein fida shahjahan poori aur naeem hashmi ne muavnat ki`
- hybrid: `is tarane mein fida shahjahan poori aur nayeem hashmi ne mavniyat ki`

**uci-01226** +3 char edits
- noisy: `Rashid Minhas ki salahiyaton ko jila bakhshne mein in ke taya Abdur Rasheed ka bohat barha hath hai`
- gold:  `rashid minhas ki salahiton ko jala bakhshne mein in ke taya abdur rasheed ka bohat bara haath hai`
- rules: `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke taya abdur rasheed ka bohat barha hath hai`
- hybrid: `rashid minhas ki salahiyaton ko zilla bakhshne mein in ke tayyar abdul rasheed ka bohat barha hath hai`

**uci-05884** +3 char edits
- noisy: `20 August 1971 baroze Friday ko T – 33 Trainer Jet Tayyarey mein bethe hue control tower se unhe pehli clearance mili`
- gold:  `20 august 1971 baroz friday ko t – 33 trainer jet tayyare mein baithe huye control tower se unhein pehli clearance mili`
- rules: `20 august 1971 baroze friday ko t – 33 trainer jet tayyarey mein baithe hue control tower se unhein pehli clearance mili`
- hybrid: `20 august 1971 baroze friday ko t – 33 trainer jet taayirey mein baithe hue control tower se unhein pehli clearance mili`

**uci-06557** +3 char edits
- noisy: `Ali brothers aur Bi Amma in ke mehman hote the`
- gold:  `ali brothers aur bi amma in ke mehman hote thay`
- rules: `ali brothers aur bhi amma in ke mehman hote the`
- hybrid: `ali brothers aur bhi amma in ke mahmno hote the`

**uci-07921** +3 char edits
- noisy: `5 lac??Toba 1000 m bhi bure ..18 lac ka dress le rhi thi to kch or hi le leti dhanka`
- gold:  `5 lakh?? toba 1000 mein bhi buray.. 18 lakh ka dress le rahi thi to kuch aur hi le leti dhang ka`
- rules: `5 lakh? toba 1000 m bhi bure.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`
- hybrid: `5 lakh? tabah 1000 m bhi bare.18 lakh ka dress le rahi thi to kuch aur hi le leti dhanka`

**uci-16619** +3 char edits
- noisy: `ap khose raho amane`
- gold:  `aap khush raho ameen`
- rules: `aap khose raho amane`
- hybrid: `aap kisose raho amane`

**uci-10236** +2 char edits
- noisy: `Bat ye hai ke koi sune na sune me to boln g`
- gold:  `baat yeh hai ke koi sune na sune mein to bolun gi`
- rules: `baat yeh hai ke koi sune na sune mein to boln ji`
- hybrid: `baat yeh hai ke koi suni na suni mein to boln ji`

**uci-10521** +2 char edits
- noisy: `Mera matlab hai tu na ayi bus kabhi milnay`
- gold:  `mera matlab hai tu na aayi bas kabhi milnay`
- rules: `mera matlab hai tu na aayi bus kabhi milnay`
- hybrid: `mera matlab hai tu na aayi bus kabhi milne`

**uci-10854** +2 char edits
- noisy: `Pakistan K 2 Elaqe Sahewal Aur Camelpor Tambaco Paida Karne K Liye Mash hor He`
- gold:  `pakistan ke 2 ilaaqe sahewal aur camelpor tambaku paida karne ke liye mashhoor hai`
- rules: `pakistan ke 2 elaqe sahewal aur camelpor tambaco paida karne ke liye mash hor hai`
- hybrid: `pakistan ke 2 elaqe sahewal aur camelpor tamboco paida karne ke liye mash ho hai`

**uci-11465** +2 char edits
- noisy: `Orangi Me Firing Se Nadeem Janbahaq`
- gold:  `orangi mein firing se nadeem jaan bahaq`
- rules: `orangi mein firing se nadeem janbahaq`
- hybrid: `aurangi mein firing se nadeem janbahaq`

**uci-12085** +2 char edits
- noisy: `Imran Khan ka kehna tha kay woh apni masrof zindagi ki wajah say inhein waqt nahi dey patey thay`
- gold:  `imran khan ka kehna tha ke woh apni masroof zindagi ki wajah se inhein waqt nahi de pate thay`
- rules: `imran khan ka kehna tha ke woh apni masrof zindagi ki wajah se inhein waqt nahi de patey the`
- hybrid: `imran khan ka kehna tha ke woh apni masrof zindagi ki wajah se inhein waqt nahi diye patey the`

**uci-18541** +2 char edits
- noisy: `Imran zana karne ghus aya he`
- gold:  `imran zina karne ghus aya hai`
- rules: `imran zana karne ghus aaya hai`
- hybrid: `imran zyada karne ghus aaya hai`

**uci-18960** +2 char edits
- noisy: `Ha jo apn walk par gaa rahe the or boys k samne gaa diya tha in ne`
- gold:  `haan jo apan walk par ga rahe thay aur boys ke saamne ga diya tha in ne`
- rules: `hai jo apn walk par gaa rahe the aur boys ke samne gaa diya tha in ne`
- hybrid: `hai jo apn walk par gaara rahe the aur boys ke samne gaa diya tha in ne`

**uci-19800** +2 char edits
- noisy: `acha bht a6a bahana banaya ap ny`
- gold:  `acha bohat acha bahana banaya aap ne`
- rules: `acha bohat a6a bahana banaya aap ne`
- hybrid: `acha bohat a6a behanah banaya aap ne`

**uci-00897** +1 char edits
- noisy: `Nuqsanat Ka Muawza Ada Karengy`
- gold:  `nuqsanat ka muawza ada karenge`
- rules: `nuqsanat ka muawza ada karenge`
- hybrid: `nuqsanat ka muawza ada karengye`

**uci-03156** +1 char edits
- noisy: `Kia sadgi hai bilkul sunnat ke mutabiq , Pakistan ke ghareeb logon ko chahiye ye sadgi apna en`
- gold:  `kya saadgi hai bilkul sunnat ke mutabiq, pakistan ke ghareeb logon ko chahiye yeh saadgi apnayen`
- rules: `kya sadgi hai bilkul sunnat ke mutabiq, pakistan ke ghareeb logon ko chahiye yeh sadgi apna en`
- hybrid: `kya sadgi hai bilkul sunnat ke mutabiq, pakistan ke ghareeb logon ko chahiye yeh sadgi apna in`

**uci-03348** +1 char edits
- noisy: `Wow The Video is Awesome & Perfect Masg For All Pakistanies`
- gold:  `wow the video is awesome & perfect message for all pakistanis`
- rules: `wow the video is awesome & perfect masg for all pakistanies`
- hybrid: `wow the video is awesome & perfect masg for all pakistaniies`

**uci-03786** +1 char edits
- noisy: `Mehnat mazdoori hotel mein nokri, truck driving, gharz zinda rehne ke liye inho ne kya kuch nahi kiya`
- gold:  `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rahne ke liye inhon ne kya kuch nahi kya`
- rules: `mehnat mazdoori hotel mein naukri, truck driving, gharz zinda rehne ke liye inhon ne kya kuch nahi kiya`
- hybrid: `mehnat mazdoori hotel mein naukri, truck driving, gharon zinda rahne ke liye inhon ne kya kuch nahi kiya`

**uci-05530** +1 char edits
- noisy: `Talimi Idaray 3 August Ko Nahi 11 August Ko Khole Jaenge`
- gold:  `taleemi idare 3 august ko nahi 11 august ko khole jayenge`
- rules: `talimi idare 3 august ko nahi 11 august ko khole jaenge`
- hybrid: `talami idare 3 august ko nahi 11 august ko khule jaenge`

**uci-06368** +1 char edits
- noisy: `1954 mein in ki shadi Makhdoom ul Mulk Syed Ghulam Meeran Shah ki sahabzadi ke sath hui`
- gold:  `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahibzadi ke sath hui`
- rules: `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shah ki sahabzadi ke sath hui`
- hybrid: `1954 mein in ki shadi makhdoom ul mulk syed ghulam meeran shaah ki sahabzadi ke sath hui`

**uci-06830** +1 char edits
- noisy: `Mujhe puchna tha friends ap ne yeh watch buy ki to kitne din me apko receive hoi plz bata den...`
- gold:  `mujhe poochna tha friends aap ne yeh watch buy ki to kitne din mein aap ko receive hui please bata den...`
- rules: `mujhe puchna tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`
- hybrid: `mujhe pichana tha friends aap ne yeh watch buy ki to kitne din mein aapko receive hui please bata dein.`

**uci-09994** +1 char edits
- noisy: `Colour tab feel na karo apnay karnamay badlo`
- gold:  `colour tab feel na karo apne karname badlo`
- rules: `colour tab feel na karo apne karnamay badlo`
- hybrid: `colour tab feel na karo apne kar namay badlo`
