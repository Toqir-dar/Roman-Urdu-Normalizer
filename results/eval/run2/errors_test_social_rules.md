# Errors: test_social / rules

- rows: 297 · CER 0.0305 · WER 0.1041
- rows with any word error: 163
- share of all char edits from the worst 10 rows: **18.4%**; from the worst 10% (29 rows): **42.5%**
  (high share = a few catastrophic rows drive CER → accept check / guard should help)

## Sentence-level failure tags

| tag | rows | share of char edits |
|---|---:|---:|
| token_limit | 0 | 0.0% |
| dropped_words | 6 | 6.7% |
| added_words | 0 | 0.0% |
| rewrite | 0 | 0.0% |

## Word-level error types (by gold language)

| type | count | UR | EN | NE | other/? |
|---|---:|---:|---:|---:|---:|
| missed | 252 | 235 | 13 | 4 | 0 |
| over_corrected | 6 | 6 | 0 | 0 | 0 |
| wrong_fix | 56 | 50 | 5 | 1 | 0 |
| deleted | 0 | 0 | 0 | 0 | 0 |
| inserted | 0 | 0 | 0 | 0 | 0 |

missed = output kept the noisy spelling · over_corrected = input was already right · wrong_fix = changed to the wrong form

### Top missed (noisy → gold / pred)

- 6× `karni` → gold `karne` / pred `karni`
- 5× `kya` → gold `kiya` / pred `kya`
- 4× `ai` → gold `aayi` / pred `ai`
- 3× `liya` → gold `liye` / pred `liya`
- 3× `hai` → gold `hain` / pred `hai`
- 3× `jhum` → gold `jhoom` / pred `jhum`
- 2× `husin` → gold `husn` / pred `husin`
- 2× `gouk` → gold `jouq` / pred `gouk`
- 2× `honi` → gold `hone` / pred `honi`
- 2× `koo` → gold `ko` / pred `koo`
- 2× `li` → gold `le` / pred `li`
- 2× `usi` → gold `use` / pred `usi`
- 2× `sa` → gold `se` / pred `sa`
- 2× `ya` → gold `yeh` / pred `ya`
- 2× `mane` → gold `man` / pred `mane`
- 2× `lagte` → gold `lagti` / pred `lagte`
- 2× `kaam` → gold `kam` / pred `kaam`
- 2× `be` → gold `bhi` / pred `be`
- 1× `zady` → gold `zade` / pred `zady`
- 1× `begaerit` → gold `begairat` / pred `begaerit`
- 1× `nawajy` → gold `nawaz` / pred `nawajy`
- 1× `gulaamo` → gold `ghulamo` / pred `gulaamo`
- 1× `ase` → gold `ise` / pred `ase`
- 1× `gea` → gold `gaya` / pred `gea`
- 1× `lanay` → gold `lane` / pred `lanay`

### Top over_corrected (noisy → gold / pred)

- 2× `main` → gold `main` / pred `mein`
- 1× `karongi` → gold `karongi` / pred `karungi`
- 1× `ho ni` → gold `honi` / pred `ho nahi`
- 1× `jai` → gold `jai` / pred `jaye`
- 1× `kiya` → gold `kiya` / pred `kya`

### Top wrong_fix (noisy → gold / pred)

- 17× `han` → gold `hai` / pred `hain`
- 3× `intne` → gold `itni` / pred `itne`
- 3× `wo` → gold `who` / pred `woh`
- 2× `thay` → gold `they` / pred `the`
- 2× `hoo` → gold `ho` / pred `hoon`
- 1× `asman` → gold `asma` / pred `aasman`
- 1× `daikha` → gold `dikha` / pred `dekha`
- 1× `liayyy` → gold `liya` / pred `liye`
- 1× `me` → gold `mein` / pred `main`
- 1× `hun ge` → gold `honge` / pred `hoon ge`
- 1× `han yai` → gold `hai` / pred `hain`
- 1× `han e` → gold `hai` / pred `hain e`
- 1× `daay sakeyngay` → gold `sakenge` / pred `sakeyngay`
- 1× `leyn` → gold `lain` / pred `leyn diya`
- 1× `dea munir` → gold `de munir` / pred `munir`
- 1× `ky` → gold `ke` / pred `ke it`
- 1× `ky it hmarey` → gold `yeh hamare` / pred `hmarey`
- 1× `yai apash` → gold `aapas` / pred `apash`
- 1× `h` → gold `hain` / pred `hai`
- 1× `kise` → gold `kaise` / pred `kisi`
- 1× `ma` → gold `mein` / pred `main`
- 1× `chuuuuurrrrrrrr` → gold `chur` / pred `chor`
- 1× `yah` → gold `yahan` / pred `yeh`
- 1× `kra` → gold `kare` / pred `kara`
- 1× `dyr` → gold `der` / pred `door`

## Worst 25 rows (by char edits)

**sn-10155** char_edits=14 CER=0.0993 WER=0.2857 tags=-
- noisy: `bs b karo ab esss kanjri koo daikha dekha ky gussa na dilwao. flood walo koo dekhaoo udhar pessay lagtay idhar sy mall miltaa rating too nahi milni.`
- gold:  `bas bhi karo ab is kanjri ko dikha dikha ke gussa na dilwao. flood walo ko dikhao udhar paise lagte idhar se maal milta rating to nahi milni.`
- pred:  `bas bhi karo ab is kanjri koo dekha dekha ke gussa na dilwao. flood walo koo dekhaoo udhar pessay lagte idhar se mall miltaa rating to nahi milni.`

**sn-11684** char_edits=13 CER=0.0743 WER=0.1562 tags=-
- noisy: `be hayai or behodgi or galat paigam ko pormote karni walo or logo tak pohnachne wale sab gunhagar hongi dunyavi shohrat ky liye karti ho wo dunya jisne fana ho jana hai`
- gold:  `be hayai aur behodgi aur galat paigham ko promote karne walo aur logo tak pahunchane wale sab gunahgar honge dunyavi shohrat ke liye karti ho woh duniya jisne fana ho jana hai`
- pred:  `be hayai aur behodgi aur galat paigham ko pormote karni walo aur logo tak pohnachne wale sab gunhagar hongi dunyavi shohrat ke liye karti ho woh duniya jisne fana ho jana hai`

**sn-00438** char_edits=12 CER=0.0916 WER=0.2857 tags=-
- noisy: `allah pak tum ko or jis jis ny saath deya sab ko jahnam dar kry gharesb sy rooti chen kaplogo ky peet ni bhrty sharum karo`
- gold:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare ghareeb se roti cheen kar aap logon ke pet nahi bharte sharam karo`
- pred:  `allah pak tum ko aur jis jis ne sath diya sab ko jahnam dar kare gharesb se roti chen kaplogo ke peet nahi bhrty sharum karo`

**sn-15735** char_edits=10 CER=0.1887 WER=0.5 tags=['dropped_words']
- noisy: `aus ko to hidayat agi magerapko abhi tak na ai`
- gold:  `us ko to hidayat aa gayi magar aapko abhi tak na aayi`
- pred:  `aus ko to hidayat agi magerapko abhi tak na ai`

**sn-22963** char_edits=10 CER=0.069 WER=0.1111 tags=-
- noisy: `yai masom logo ki mhbtain han jo aaj chote choti khushiyan dati han dosron ko. allah is ko khush rakhy. allah ky ghar koe kumter nahi hai`
- gold:  `yeh masoom logo ki mohabbatein hain jo aaj choti choti khushiyan deti hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`
- pred:  `yeh masoom logo ki mhbtain hain jo aaj chote choti khushiyan dati hain doosron ko. allah is ko khush rakhe. allah ke ghar koi kumter nahi hai`

**sn-16711** char_edits=9 CER=0.1731 WER=0.5 tags=-
- noisy: `haraam zady begaerit besharm khoty nawajy dy gulaamo`
- gold:  `haraam zade begairat besharam khote nawaz de ghulamo`
- pred:  `haraam zady begaerit besharam khote nawajy de gulaamo`

**sn-12847** char_edits=9 CER=0.0577 WER=0.1667 tags=-
- noisy: `labaik ya rasool allah. ky gilson nain sirf pani pilaya gata hai or log gouk dar gouk allah tallah ki raza ki khatir aa rahay hain. labaik ya rasool allah.`
- gold:  `labbaik ya rasool allah. ke gilson mein sirf pani pilaya jata hai aur log jouq dar jouq allah taala ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`
- pred:  `labbaik ya rasool allah. ke gilson nain sirf pani pilaya gata hai aur log gouk dar gouk allah tallah ki raza ki khatir aa rahe hain. labbaik ya rasool allah.`

**sn-07947** char_edits=9 CER=0.0909 WER=0.2857 tags=['dropped_words']
- noisy: `yai galat hai bakri ky naam prapbakre ky chote se bachy ko ziba krhe ho sharam ani chahiye`
- gold:  `yeh galat hai bakri ke naam par aap bakre ke chote se bache ko ziba kar rahe ho sharam aani chahiye`
- pred:  `yeh galat hai bakri ke naam prapbakre ke chote se bache ko ziba krhe ho sharam ani chahiye`

**sn-02003** char_edits=9 CER=0.06 WER=0.1613 tags=-
- noisy: `drame . koe yai to pauchay in sy k. intne nafrat hoo kyu rahe hai army sy logo ko .. dramay bazi hai.. shahedon ka naam laga kar apni sisasat kar rahay hain`
- gold:  `drame. koi yeh to poochhe in se ke. itni nafrat ho kyun rahi hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni siyasat kar rahe hain`
- pred:  `drame. koi yeh to pauchay in se ke. itne nafrat hoon kyun rahe hai army se logo ko. drame bazi hai. shahedon ka naam laga kar apni sisasat kar rahe hain`

**sn-17500** char_edits=9 CER=0.15 WER=0.4444 tags=-
- noisy: `hum peshawar kai log naturally allahhamdullilah pyaray hotai hai...`
- gold:  `hum peshawar ke log naturally alhamdulillah pyare hote hain.`
- pred:  `hum peshawar kai log naturally allahhamdullilah pyare hoti hai.`

**sn-24865** char_edits=8 CER=0.1633 WER=0.4 tags=-
- noisy: `ya orat han e batmez or achi ni lag rahe`
- gold:  `yeh aurat hai hi badtameez aur achi nahi lag rahe`
- pred:  `ya aurat hain e batmez aur achi nahi lag rahe`

**sn-05369** char_edits=8 CER=0.0792 WER=0.1818 tags=-
- noisy: `mulk ko loot ky it hmarey taxes se yehe krsakty yai log ab ghareeb awam ko to taraqi deney se rhe..`
- gold:  `mulk ko loot ke yeh hamare taxes se yahi kar sakte yeh log ab ghareeb awam ko to taraqi dene se rahe.`
- pred:  `mulk ko loot ke it hmarey taxes se yahi krsakty yeh log ab ghareeb awam ko to taraqi dene se rahe.`

**sn-04145** char_edits=8 CER=0.1194 WER=0.3571 tags=-
- noisy: `na jani smajh he ni ata kyun yai apash me he ladte rahiti hai`
- gold:  `na jane samajh hi nahi aata kyun yeh aapas mein hi ladte rehte hain`
- pred:  `na jani smajh hi nahi aata kyun yeh apash mein hi ladte rahiti hai`

**sn-16718** char_edits=8 CER=0.065 WER=0.2609 tags=-
- noisy: `hakeem sahab allah tallaapko jazay khair dy saalo se amal duay suntay hoo wazify parhty hoapki wazifo se faiz pahucha hai`
- gold:  `hakeem sahab allah taala aapko jazay khair de saalo se amal duay sunte ho wazify parhte ho aapki wazifo se faiz pahucha hai`
- pred:  `hakeem sahab allah tallaapko jazay khair de saalo se amal duay sunte hoon wazify parhty hoapki wazifo se faiz pahucha hai`

**sn-03095** char_edits=8 CER=0.32 WER=1.0 tags=-
- noisy: `mane jhum mane jhum jhum`
- gold:  `man jhoom man jhoom jhoom`
- pred:  `mane jhum mane jhum jhum`

**sn-14587** char_edits=8 CER=0.1212 WER=0.3077 tags=-
- noisy: `inho ny kaano nafiz karni walo ke saath kae kaam anjam deay hain`
- gold:  `inhon ne qanoon nafiz karne walon ke sath kai kaam anjam diye hain`
- pred:  `inhon ne kaano nafiz karni walo ke sath ke kaam anjam diye hain`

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

**sn-25310** char_edits=7 CER=0.14 WER=0.4 tags=-
- noisy: `comment daknaka liya kon kon aya han like har`
- gold:  `comment dekhne ke liye kaun kaun aaya hai like har`
- pred:  `comment daknaka liya kaun kaun aaya hain like har`

**sn-15374** char_edits=7 CER=0.0972 WER=0.4 tags=-
- noisy: `karachi ponch jao mil jaye gi# ya quetta sa ncpa utha ky modify karlo`
- gold:  `karachi pahunch jao mil jaye gi #ya quetta se ncpa utha ke modify kar lo`
- pred:  `karachi ponch jao mil jaye gi# ya quetta sa ncpa utha ke modify karlo`

**sn-20254** char_edits=7 CER=0.1346 WER=0.5455 tags=['dropped_words']
- noisy: `jeetne baar suno utne baar or suneko mankarta he`
- gold:  `jitni baar suno utni baar aur sunne ko man karta hai`
- pred:  `jeetne baar suno utne baar aur suneko mankarta hai`

**sn-23810** char_edits=7 CER=0.0795 WER=0.2778 tags=-
- noisy: `yah hamara ilaka han yah par exident aam han in ko ibrat naak anjam da lakin kra kon`
- gold:  `yeh hamara ilaqa hai yahan par exident aam hai in ko ibrat naak anjam da lekin kare kaun`
- pred:  `yeh hamara ilaka hain yeh par exident aam hain in ko ibrat naak anjam da lekin kara kaun`

**sn-27579** char_edits=7 CER=0.1228 WER=0.25 tags=-
- noisy: `sir kya ap mjse msgs py bat kar sakti hay please`
- gold:  `sir kya aap mujh se messages pe baat kar sakti hai please`
- pred:  `sir kya aap mjse msgs pe baat kar sakti hai please`

**sn-04963** char_edits=6 CER=0.0732 WER=0.1667 tags=-
- noisy: `bhai kya siriyel tha bhai kasam se dil ko chu gaya kya love story hya bhai im forom`
- gold:  `bhai kya serial tha bhai kasam se dil ko chhu gaya kya love story hai bhai im from`
- pred:  `bhai kya siriyel tha bhai kasam se dil ko chhu gaya kya love story hya bhai im forom`
