# Builds the duʿāʾ library (lib.json) for the Umrah companion.
# Qur'an text is taken verbatim from quran-json 3.1.2 (Uthmani text of the Noble Qur'an Encyclopedia,
# KFGQPC encoding, matching the Uthmanic Hafs font). Hadith wording and grades were checked on sunnah.com.
# Meanings and transliterations are our own.
import json, re, sys
Q = json.load(open(sys.argv[1]))
STOP = '\u06D6\u06D7\u06D8\u06D9\u06DA\u06DB\u06DE'

import unicodedata
def bare(x):
    x = unicodedata.normalize('NFD', x).replace('\u0671', '\u0627').replace('\u0670', '')
    return ''.join(ch for ch in x if not unicodedata.category(ch).startswith('M') and ch not in STOP + '\u0640')
def qv(s, a, start=None, end=None):
    w = Q[s - 1]['verses'][a - 1]['text'].replace('\u06DE', '').split()
    i = 0 if start is None else next(k for k, x in enumerate(w) if bare(x)==bare(start))
    j = len(w) if end is None else next(k for k, x in enumerate(w) if k >= i and bare(x)==bare(end)) + 1
    t = ' '.join(w[i:j]).strip(STOP + ' ')
    t = re.sub(r'^(.)\u0651', r'\1', t)  # drop the doubling that only comes from joining the previous word
    return t

C = {'forg': 'Forgiveness', 'mercy': 'Mercy', 'guide': 'Guidance and steadfastness', 'parents': 'Parents',
     'family': 'Spouses and children', 'health': 'Health and healing', 'protect': 'Protection from harm',
     'rizq': 'Provision', 'relief': 'Relief from hardship', 'know': 'Knowledge', 'grat': 'Gratitude',
     'jannah': 'Jannah and the Hereafter', 'fire': 'Protection from the Fire', 'ummah': 'The Ummah',
     'dhikr': 'Remembrance and praise'}

L = []
def add(id, c, a, t, m, src, gr=None, q=False):
    L.append(dict(id=id, c=c, a=a, t=t, m=m, src=src, gr=gr, q=q))

# --- Qur'an ---
add('q7_23', ['forg', 'mercy'], qv(7, 23, 'رَبَّنَا'), "Rabbanā ẓalamnā anfusanā wa il-lam taghfir lanā wa tarḥamnā lanakūnanna minal-khāsirīn.",
    "Our Lord, we have wronged ourselves. If You do not forgive us and have mercy on us, we will surely be among the losers.", "Qur'an 7:23", q=True)
add('q3_16', ['forg', 'fire'], qv(3, 16, 'رَبَّنَآ'), "Rabbanā innanā āmannā faghfir lanā dhunūbanā wa qinā ʿadhāban-nār.",
    "Our Lord, we have believed, so forgive us our sins and protect us from the punishment of the Fire.", "Qur'an 3:16", q=True)
add('q3_147', ['forg', 'guide'], qv(3, 147, 'رَبَّنَا'), "Rabbanaghfir lanā dhunūbanā wa isrāfanā fī amrinā wa thabbit aqdāmanā wanṣurnā ʿalal-qawmil-kāfirīn.",
    "Our Lord, forgive us our sins and our excesses in our affairs, make our feet firm, and help us against the disbelieving people.", "Qur'an 3:147", q=True)
add('q3_193', ['forg', 'jannah'], (lambda w: ' '.join(w[[i for i,x in enumerate(w) if bare(x)=='ربنا'][1]:]))(qv(3, 193).split()),
    "Rabbanā faghfir lanā dhunūbanā wa kaffir ʿannā sayyiʾātinā wa tawaffanā maʿal-abrār.",
    "Our Lord, forgive us our sins, wipe away our misdeeds, and take our souls with the righteous.", "Qur'an 3:193 (second part)", q=True)
add('q2_286', ['forg', 'mercy'], qv(2, 286, 'رَبَّنَا'), "Rabbanā lā tuʾākhidhnā in nasīnā aw akhṭaʾnā, rabbanā wa lā taḥmil ʿalaynā iṣran kamā ḥamaltahu ʿalal-ladhīna min qablinā, rabbanā wa lā tuḥammilnā mā lā ṭāqata lanā bih, waʿfu ʿannā waghfir lanā warḥamnā, anta mawlānā fanṣurnā ʿalal-qawmil-kāfirīn.",
    "Our Lord, do not take us to task if we forget or make a mistake. Our Lord, do not place on us a burden like the one You placed on those before us. Our Lord, do not load us with more than we can bear. Pardon us, forgive us and have mercy on us. You are our Protector, so help us against the disbelieving people.", "Qur'an 2:286 (second part)", q=True)
add('q23_118', ['mercy', 'forg'], qv(23, 118, 'رَّبِّ'), "Rabbighfir warḥam wa anta khayrur-rāḥimīn.",
    "My Lord, forgive and have mercy, for You are the best of those who show mercy.", "Qur'an 23:118", q=True)
add('q18_10', ['mercy', 'guide'], qv(18, 10, 'رَبَّنَآ'), "Rabbanā ātinā min ladunka raḥmatan wa hayyiʾ lanā min amrinā rashadā.",
    "Our Lord, grant us mercy from Yourself and guide us rightly in our affair.", "Qur'an 18:10", q=True)
add('q1_6', ['guide'], qv(1, 6), "Ihdinaṣ-ṣirāṭal-mustaqīm.", "Guide us to the straight path.", "Qur'an 1:6", q=True)
add('q3_8', ['guide', 'mercy'], qv(3, 8), "Rabbanā lā tuzigh qulūbanā baʿda idh hadaytanā wa hab lanā min ladunka raḥmah, innaka antal-wahhāb.",
    "Our Lord, do not let our hearts swerve after You have guided us, and grant us mercy from Yourself. You are the Giver.", "Qur'an 3:8", q=True)
add('q2_250', ['guide', 'relief'], qv(2, 250, 'رَبَّنَآ'), "Rabbanā afrigh ʿalaynā ṣabran wa thabbit aqdāmanā wanṣurnā ʿalal-qawmil-kāfirīn.",
    "Our Lord, pour patience upon us, make our feet firm, and help us against the disbelieving people.", "Qur'an 2:250", q=True)
add('q17_24', ['parents'], qv(17, 24, 'رَّبِّ'), "Rabbir-ḥamhumā kamā rabbayānī ṣaghīrā.",
    "My Lord, have mercy on them both, as they raised me when I was small.", "Qur'an 17:24", q=True)
add('q14_41', ['parents', 'forg', 'ummah'], qv(14, 41), "Rabbanaghfir lī wa li-wālidayya wa lil-muʾminīna yawma yaqūmul-ḥisāb.",
    "Our Lord, forgive me, my parents and the believers on the Day the reckoning takes place.", "Qur'an 14:41", q=True)
add('q71_28', ['parents', 'ummah'], qv(71, 28, None, 'وَٱلۡمُؤۡمِنَٰتِ'), "Rabbighfir lī wa li-wālidayya wa liman dakhala baytiya muʾminan wa lil-muʾminīna wal-muʾmināt.",
    "My Lord, forgive me, my parents, whoever enters my home as a believer, and the believing men and women.", "Qur'an 71:28 (first part)", q=True)
add('q25_74', ['family'], qv(25, 74, 'رَبَّنَا'), "Rabbanā hab lanā min azwājinā wa dhurriyyātinā qurrata aʿyunin wajʿalnā lil-muttaqīna imāmā.",
    "Our Lord, grant us from our spouses and children the coolness of our eyes, and make us leaders of the God-conscious.", "Qur'an 25:74", q=True)
add('q3_38', ['family'], qv(3, 38, 'رَبِّ'), "Rabbi hab lī min ladunka dhurriyyatan ṭayyibah, innaka samīʿud-duʿāʾ.",
    "My Lord, grant me from Yourself good offspring. You hear every prayer.", "Qur'an 3:38", q=True)
add('q14_40', ['family'], qv(14, 40), "Rabbij-ʿalnī muqīmaṣ-ṣalāti wa min dhurriyyatī, rabbanā wa taqabbal duʿāʾ.",
    "My Lord, make me steadfast in prayer, and my descendants too. Our Lord, accept my prayer.", "Qur'an 14:40", q=True)
add('q2_128', ['family', 'ummah'], qv(2, 128), "Rabbanā wajʿalnā muslimayni laka wa min dhurriyyatinā ummatan muslimatan lak, wa arinā manāsikanā wa tub ʿalaynā, innaka antat-tawwābur-raḥīm.",
    "Our Lord, make us submit to You, and make from our descendants a nation that submits to You. Show us our rites and accept our repentance. You are the Accepter of repentance, the Merciful.", "Qur'an 2:128", q=True)
add('q21_83', ['health', 'relief'], qv(21, 83, 'أَنِّي'), "Annī massaniyaḍ-ḍurru wa anta arḥamur-rāḥimīn.",
    "Harm has touched me, and You are the most merciful of the merciful.", "Qur'an 21:83 (the duʿāʾ of Ayyūb)", q=True)
add('q28_24', ['rizq'], qv(28, 24, 'رَبِّ'), "Rabbi innī limā anzalta ilayya min khayrin faqīr.",
    "My Lord, I am in need of whatever good You send down to me.", "Qur'an 28:24 (the duʿāʾ of Mūsā)", q=True)
add('q21_87', ['relief', 'forg'], qv(21, 87, 'لَّآ'), "Lā ilāha illā anta subḥānaka innī kuntu minaẓ-ẓālimīn.",
    "There is no god but You. Glory be to You. I have been among the wrongdoers.", "Qur'an 21:87 (the duʿāʾ of Yūnus)", q=True)
add('q3_173', ['relief', 'protect'], qv(3, 173, 'حَسۡبُنَا'), "Ḥasbunallāhu wa niʿmal-wakīl.",
    "Allah is enough for us, and He is the best Disposer of affairs.", "Qur'an 3:173", q=True)
add('q20_25', ['know', 'relief'], ' '.join([qv(20, 25, 'رَبِّ'), qv(20, 26), qv(20, 27), qv(20, 28)]),
    "Rabbish-raḥ lī ṣadrī, wa yassir lī amrī, waḥlul ʿuqdatan min lisānī, yafqahū qawlī.",
    "My Lord, open my heart for me, make my task easy for me, and untie the knot from my tongue so they understand my speech.", "Qur'an 20:25–28 (the duʿāʾ of Mūsā)", q=True)
add('q20_114', ['know'], qv(20, 114, 'رَّبِّ'), "Rabbi zidnī ʿilmā.", "My Lord, increase me in knowledge.", "Qur'an 20:114", q=True)
add('q27_19', ['grat', 'parents'], qv(27, 19, 'رَبِّ'), "Rabbi awziʿnī an ashkura niʿmatakal-latī anʿamta ʿalayya wa ʿalā wālidayya wa an aʿmala ṣāliḥan tarḍāhu wa adkhilnī bi-raḥmatika fī ʿibādikaṣ-ṣāliḥīn.",
    "My Lord, inspire me to be grateful for the favour You have given me and my parents, and to do good that pleases You. Admit me, by Your mercy, among Your righteous servants.", "Qur'an 27:19 (the duʿāʾ of Sulaymān)", q=True)
add('q2_127', ['grat', 'dhikr'], qv(2, 127, 'رَبَّنَا'), "Rabbanā taqabbal minnā, innaka antas-samīʿul-ʿalīm.",
    "Our Lord, accept this from us. You are the All-Hearing, the All-Knowing.", "Qur'an 2:127 (said by Ibrāhīm and Ismāʿīl while raising the Kaʿbah)", q=True)
add('q2_201', ['jannah', 'fire'], qv(2, 201, 'رَبَّنَآ'), "Rabbanā ātinā fid-dunyā ḥasanatan wa fil-ākhirati ḥasanatan wa qinā ʿadhāban-nār.",
    "Our Lord, give us good in this world and good in the Hereafter, and protect us from the punishment of the Fire.", "Qur'an 2:201", q=True)
add('q66_11', ['jannah'], qv(66, 11, 'رَبِّ', 'ٱلۡجَنَّةِ'), "Rabbibni lī ʿindaka baytan fil-jannah.",
    "My Lord, build for me a house near You in Paradise.", "Qur'an 66:11 (the duʿāʾ of Āsiyah)", q=True)
add('q3_194', ['jannah'], qv(3, 194), "Rabbanā wa ātinā mā waʿadtanā ʿalā rusulika wa lā tukhzinā yawmal-qiyāmah, innaka lā tukhliful-mīʿād.",
    "Our Lord, give us what You promised us through Your messengers, and do not disgrace us on the Day of Resurrection. You never break Your promise.", "Qur'an 3:194", q=True)
add('q25_65', ['fire'], qv(25, 65, 'رَبَّنَا') + ' ' + qv(25, 66), "Rabbanaṣrif ʿannā ʿadhāba jahannam, inna ʿadhābahā kāna gharāmā, innahā sāʾat mustaqarran wa muqāmā.",
    "Our Lord, turn away from us the punishment of Hell. Its punishment is lasting; it is an evil place to settle and stay.", "Qur'an 25:65–66", q=True)
add('q59_10', ['ummah', 'forg'], qv(59, 10, 'رَبَّنَا'), "Rabbanaghfir lanā wa li-ikhwāninal-ladhīna sabaqūnā bil-īmān, wa lā tajʿal fī qulūbinā ghillan lil-ladhīna āmanū, rabbanā innaka raʾūfur-raḥīm.",
    "Our Lord, forgive us and our brothers who came to faith before us, and leave no ill will in our hearts toward the believers. Our Lord, You are Kind and Merciful.", "Qur'an 59:10", q=True)

# --- Sunnah (wording and grades checked on sunnah.com) ---
H = lambda **k: add(**k)
H(id='h_istighfar', c=['forg'], a="اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَهَ إِلَّا أَنْتَ، خَلَقْتَنِي وَأَنَا عَبْدُكَ، وَأَنَا عَلَى عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوءُ لَكَ بِذَنْبِي، فَاغْفِرْ لِي، فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ",
  t="Allāhumma anta rabbī lā ilāha illā ant, khalaqtanī wa ana ʿabduk, wa ana ʿalā ʿahdika wa waʿdika mastaṭaʿt, aʿūdhu bika min sharri mā ṣanaʿt, abūʾu laka bi-niʿmatika ʿalayya, wa abūʾu laka bi-dhanbī, faghfir lī, fa-innahu lā yaghfirudh-dhunūba illā ant.",
  m="O Allah, You are my Lord; there is no god but You. You created me and I am Your servant, and I keep Your covenant and promise as best I can. I seek refuge in You from the evil I have done. I acknowledge Your favour on me and I acknowledge my sin, so forgive me, for no one forgives sins but You.",
  src="Ṣaḥīḥ al-Bukhārī 6306", gr="Authentic (al-Bukhārī). Called the best way to seek forgiveness.")
H(id='h_afw', c=['forg', 'mercy'], a="اللَّهُمَّ إِنَّكَ عَفُوٌّ كَرِيمٌ تُحِبُّ الْعَفْوَ فَاعْفُ عَنِّي", t="Allāhumma innaka ʿafuwwun karīmun tuḥibbul-ʿafwa faʿfu ʿannī.",
  m="O Allah, You are Pardoning and Generous, and You love to pardon, so pardon me.", src="Jāmiʿ at-Tirmidhī 3513", gr="Ḥasan ṣaḥīḥ (at-Tirmidhī). Some editions omit «karīm».")
H(id='h_tub', c=['forg'], a="رَبِّ اغْفِرْ لِي وَتُبْ عَلَيَّ إِنَّكَ أَنْتَ التَّوَّابُ الرَّحِيمُ", t="Rabbighfir lī wa tub ʿalayya innaka antat-tawwābur-raḥīm.",
  m="My Lord, forgive me and accept my repentance. You are the Accepter of repentance, the Merciful.", src="Sunan Abī Dāwūd 1516", gr="Ṣaḥīḥ (al-Albānī). The Prophet ﷺ was heard saying it a hundred times in one sitting.")
H(id='h_qulub', c=['guide'], a="يَا مُقَلِّبَ الْقُلُوبِ ثَبِّتْ قَلْبِي عَلَى دِينِكَ", t="Yā muqallibal-qulūb, thabbit qalbī ʿalā dīnik.",
  m="O Turner of hearts, keep my heart firm on Your religion.", src="Jāmiʿ at-Tirmidhī 2140", gr="Ḥasan (at-Tirmidhī).")
H(id='h_sarrif', c=['guide'], a="اللَّهُمَّ مُصَرِّفَ الْقُلُوبِ صَرِّفْ قُلُوبَنَا عَلَى طَاعَتِكَ", t="Allāhumma muṣarrifal-qulūb, ṣarrif qulūbanā ʿalā ṭāʿatik.",
  m="O Allah, Director of hearts, direct our hearts to obeying You.", src="Ṣaḥīḥ Muslim 2654", gr="Authentic (Muslim).")
H(id='h_huda', c=['guide', 'rizq'], a="اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَى وَالتُّقَى وَالْعَفَافَ وَالْغِنَى", t="Allāhumma innī asʾalukal-hudā wat-tuqā wal-ʿafāfa wal-ghinā.",
  m="O Allah, I ask You for guidance, piety, chastity and freedom from need.", src="Ṣaḥīḥ Muslim 2721", gr="Authentic (Muslim).")
H(id='h_afini', c=['health'], a="اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي فِي سَمْعِي، اللَّهُمَّ عَافِنِي فِي بَصَرِي، لَا إِلَهَ إِلَّا أَنْتَ",
  t="Allāhumma ʿāfinī fī badanī, Allāhumma ʿāfinī fī samʿī, Allāhumma ʿāfinī fī baṣarī, lā ilāha illā ant.",
  m="O Allah, keep my body well. O Allah, keep my hearing well. O Allah, keep my sight well. There is no god but You.", src="Sunan Abī Dāwūd 5090", gr="Ḥasan chain (al-Albānī). Said three times, morning and evening.")
H(id='h_shifa', c=['health'], a="اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَأْسَ، اشْفِهِ وَأَنْتَ الشَّافِي، لَا شِفَاءَ إِلَّا شِفَاؤُكَ، شِفَاءً لَا يُغَادِرُ سَقَمًا",
  t="Allāhumma rabban-nās, adhhibil-baʾs, ishfihi wa antash-shāfī, lā shifāʾa illā shifāʾuk, shifāʾan lā yughādiru saqamā.",
  m="O Allah, Lord of mankind, remove the illness. Heal him, for You are the Healer. There is no healing but Yours, a healing that leaves no sickness behind.", src="Ṣaḥīḥ al-Bukhārī 5743", gr="Authentic (al-Bukhārī). Said for someone who is ill; for a woman say «ishfihā» (اشْفِهَا).")
H(id='h_bismillah', c=['protect'], a="بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ فِي الْأَرْضِ وَلَا فِي السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ",
  t="Bismillāhil-ladhī lā yaḍurru maʿasmihī shayʾun fil-arḍi wa lā fis-samāʾ, wa huwas-samīʿul-ʿalīm.",
  m="In the name of Allah, with whose name nothing on earth or in the heavens can cause harm, and He is the All-Hearing, the All-Knowing.", src="Sunan Abī Dāwūd 5088", gr="Ṣaḥīḥ (al-Albānī). Said three times, morning and evening.")
H(id='h_kalimat', c=['protect'], a="أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ", t="Aʿūdhu bi-kalimātillāhit-tāmmāti min sharri mā khalaq.",
  m="I seek refuge in Allah's perfect words from the evil of what He has created.", src="Ṣaḥīḥ Muslim 2708", gr="Authentic (Muslim). Said on stopping at a place.")
H(id='h_ikfini', c=['rizq'], a="اللَّهُمَّ اكْفِنِي بِحَلَالِكَ عَنْ حَرَامِكَ، وَأَغْنِنِي بِفَضْلِكَ عَمَّنْ سِوَاكَ", t="Allāhummakfinī bi-ḥalālika ʿan ḥarāmik, wa aghninī bi-faḍlika ʿamman siwāk.",
  m="O Allah, let what You have made lawful be enough for me instead of what You have forbidden, and by Your bounty make me independent of all but You.", src="Jāmiʿ at-Tirmidhī 3563", gr="Ḥasan (Darussalam). Taught for relief from debt.")
H(id='h_karb', c=['relief'], a="لَا إِلَهَ إِلَّا اللَّهُ الْعَظِيمُ الْحَلِيمُ، لَا إِلَهَ إِلَّا اللَّهُ رَبُّ الْعَرْشِ الْعَظِيمِ، لَا إِلَهَ إِلَّا اللَّهُ رَبُّ السَّمَاوَاتِ وَرَبُّ الْأَرْضِ وَرَبُّ الْعَرْشِ الْكَرِيمِ",
  t="Lā ilāha illallāhul-ʿaẓīmul-ḥalīm, lā ilāha illallāhu rabbul-ʿarshil-ʿaẓīm, lā ilāha illallāhu rabbus-samāwāti wa rabbul-arḍi wa rabbul-ʿarshil-karīm.",
  m="There is no god but Allah, the Mighty, the Forbearing. There is no god but Allah, Lord of the mighty Throne. There is no god but Allah, Lord of the heavens, Lord of the earth and Lord of the noble Throne.", src="Ṣaḥīḥ al-Bukhārī 6346", gr="Authentic (al-Bukhārī). Said in times of distress.")
H(id='h_hamm', c=['relief'], a="اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَزَنِ، وَالْعَجْزِ وَالْكَسَلِ، وَالْجُبْنِ وَالْبُخْلِ، وَضَلَعِ الدَّيْنِ وَغَلَبَةِ الرِّجَالِ",
  t="Allāhumma innī aʿūdhu bika minal-hammi wal-ḥazan, wal-ʿajzi wal-kasal, wal-jubni wal-bukhl, wa ḍalaʿid-dayni wa ghalabatir-rijāl.",
  m="O Allah, I seek refuge in You from worry and grief, from helplessness and laziness, from cowardice and miserliness, and from the burden of debt and being overpowered by others.", src="Ṣaḥīḥ al-Bukhārī 6369", gr="Authentic (al-Bukhārī).")
H(id='h_ilm', c=['know', 'rizq'], a="اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا، وَرِزْقًا طَيِّبًا، وَعَمَلًا مُتَقَبَّلًا", t="Allāhumma innī asʾaluka ʿilman nāfiʿā, wa rizqan ṭayyibā, wa ʿamalan mutaqabbalā.",
  m="O Allah, I ask You for beneficial knowledge, good provision and deeds that are accepted.", src="Sunan Ibn Mājah 925", gr="Ṣaḥīḥ (Darussalam). Said after Fajr.")
H(id='h_shukr', c=['grat'], a="اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ وَشُكْرِكَ وَحُسْنِ عِبَادَتِكَ", t="Allāhumma aʿinnī ʿalā dhikrika wa shukrika wa ḥusni ʿibādatik.",
  m="O Allah, help me to remember You, to thank You and to worship You well.", src="Sunan Abī Dāwūd 1522", gr="Ṣaḥīḥ (al-Albānī). Advised after every prayer.")
H(id='h_jannah', c=['jannah', 'fire'], a="اللَّهُمَّ إِنِّي أَسْأَلُكَ الْجَنَّةَ وَأَعُوذُ بِكَ مِنَ النَّارِ", t="Allāhumma innī asʾalukal-jannata wa aʿūdhu bika minan-nār.",
  m="O Allah, I ask You for Paradise and seek refuge in You from the Fire.", src="Sunan Abī Dāwūd 792", gr="Ṣaḥīḥ (al-Albānī).")
H(id='h_arbaʿ', c=['fire', 'protect'], a="اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عَذَابِ جَهَنَّمَ، وَمِنْ عَذَابِ الْقَبْرِ، وَمِنْ فِتْنَةِ الْمَحْيَا وَالْمَمَاتِ، وَمِنْ شَرِّ فِتْنَةِ الْمَسِيحِ الدَّجَّالِ",
  t="Allāhumma innī aʿūdhu bika min ʿadhābi jahannam, wa min ʿadhābil-qabr, wa min fitnatil-maḥyā wal-mamāt, wa min sharri fitnatil-masīḥid-dajjāl.",
  m="O Allah, I seek refuge in You from the punishment of Hell, from the punishment of the grave, from the trials of life and death, and from the evil of the trial of the False Messiah.", src="Ṣaḥīḥ Muslim 588", gr="Authentic (Muslim). Said after the last tashahhud.")
H(id='h_subhan', c=['dhikr'], a="سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ الْعَظِيمِ", t="Subḥānallāhi wa bi-ḥamdih, subḥānallāhil-ʿaẓīm.",
  m="Glory be to Allah and praise be to Him. Glory be to Allah, the Mighty.", src="Ṣaḥīḥ al-Bukhārī 6406", gr="Authentic (al-Bukhārī). Light on the tongue, heavy on the scale.")
H(id='h_arbaʿ_kalimat', c=['dhikr'], a="سُبْحَانَ اللَّهِ، وَالْحَمْدُ لِلَّهِ، وَلَا إِلَهَ إِلَّا اللَّهُ، وَاللَّهُ أَكْبَرُ", t="Subḥānallāh, wal-ḥamdu lillāh, wa lā ilāha illallāh, wallāhu akbar.",
  m="Glory be to Allah, praise be to Allah, there is no god but Allah, and Allah is the Greatest.", src="Ṣaḥīḥ Muslim 2137", gr="Authentic (Muslim). The words most beloved to Allah.")
H(id='h_hawqala', c=['dhikr', 'relief'], a="لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ", t="Lā ḥawla wa lā quwwata illā billāh.",
  m="There is no might and no power except with Allah.", src="Ṣaḥīḥ al-Bukhārī 6384", gr="Authentic (al-Bukhārī). A treasure of Paradise.")

T = {'q7_23': 'We have wronged ourselves', 'q3_16': 'We have believed, so forgive us', 'q3_147': 'Forgive our sins and excesses', 'q3_193': 'Take our souls with the righteous', 'q2_286': 'Do not burden us beyond our strength', 'q23_118': 'Forgive and have mercy', 'q18_10': 'Grant us mercy and right guidance', 'q1_6': 'Guide us to the straight path', 'q3_8': 'Do not let our hearts swerve', 'q2_250': 'Pour patience upon us', 'q17_24': 'Have mercy on my parents', 'q14_41': 'Forgive me and my parents', 'q71_28': 'Forgive my parents and the believers', 'q25_74': 'Spouses and children who bring joy', 'q3_38': 'Grant me good offspring', 'q14_40': 'Make me and my children steadfast in prayer', 'q2_128': 'Make us and our descendants Muslim', 'q21_83': 'Harm has touched me', 'q28_24': 'I am in need of Your good', 'q21_87': 'The duʿāʾ of Yūnus', 'q3_173': 'Allah is enough for us', 'q20_25': 'Open my heart and ease my task', 'q20_114': 'Increase me in knowledge', 'q27_19': 'Inspire me to be grateful', 'q2_127': 'Accept this from us', 'q2_201': 'Good in this world and the next', 'q66_11': 'A house near You in Paradise', 'q3_194': 'Give us what You promised', 'q25_65': 'Turn away the punishment of Hell', 'q59_10': 'Forgive us and those before us', 'h_istighfar': 'The best way to seek forgiveness', 'h_afw': 'You love to pardon, so pardon me', 'h_tub': 'Forgive me and accept my repentance', 'h_qulub': 'Keep my heart firm', 'h_sarrif': 'Direct our hearts to obedience', 'h_huda': 'Guidance, piety, chastity and contentment', 'h_afini': 'Wellbeing in body, hearing and sight', 'h_shifa': 'For someone who is ill', 'h_bismillah': "Protection by Allah's name", 'h_kalimat': "Refuge in Allah's perfect words", 'h_ikfini': 'Make the lawful enough for me', 'h_karb': 'In times of distress', 'h_hamm': 'Refuge from worry and grief', 'h_ilm': 'Beneficial knowledge and good provision', 'h_shukr': 'Help me remember, thank and worship You', 'h_jannah': 'Paradise, and refuge from the Fire', 'h_arbaʿ': 'Refuge from four trials', 'h_subhan': 'Glory and praise', 'h_arbaʿ_kalimat': 'The four most beloved words', 'h_hawqala': 'No might nor power but with Allah'}
for d in L: d['h'] = T[d['id']]
out = {'cats': C, 'lib': L, 'source': 'Qur\'an text: quran-json 3.1.2 (Noble Qur\'an Encyclopedia, Uthmani). Hadith wording and grades: sunnah.com, checked 20 Dec 2026.'}
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(L), 'duas')
for d in L:
    if d['q']: print(d['id'], d['a'])
