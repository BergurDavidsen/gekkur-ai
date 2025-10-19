# Gekkur Agent

Hetta er eitt program, sum kann simulera at snara hjólið í Gekkinum. Eg havi so gjørt nakrar agentar sum skulu latast at vera spælarar. Málið hjá mær var at finna útav nær man optimalt skal steðga ella snara umaftur.

Fyri at finna útav tí, so havi eg gjørt nakrar ymsar spælarir við ymsum instruktiónum:

- **RandomPlayer**: Slær platt ella krónu um hann skal fara víðari ella ikki.
- **StopPlayer**: Steðgar altíð í fyrstu rundu.
- **ConditionalStop**: Ferð bara víðari um hann rakar $60.000$ á fyrsta snarið. Annars steðgar hann.
- **Agent**: Hetta er tann agenturin sum verður trenaður at finna tað optimalu policies fyri hvørt úrslit. Hann verður trenaður við at spæla $500.000$ spøl, og updaterar seg sjálvan útfrá hvat hann valdi og hvussu nógv hann vann.

**Agent** verður trenaður við ***reinforcement learning*** við brúk av ***Q Tables***. Við hesum lærir hann tann optimala policy fyri hvørt snar av hjólinum, bert við at spæla nóg nógv spøl.

Tað eru so tveir mátar eg havi hugsað man kann spæla Gekkin. Tann fyrst er har man koyrir alt í ein leypa, og hin er tá man fordeilir tað. Um vit ganga út frá at man kann vinna $1.000.000$kr, og vit siga hinir leyparnir er 0, tí teir leggja tey flestu ikki í, so síggja úrslitini hjá teimum ymsu spælarunum soleiðis út:

## Alt í einum leypa

### ConditionalStop Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 40,000 | 125,335 | 25.07% |
| 120,000 | 83,130 | 16.63% |
| 90,000 | 83,080 | 16.62% |
| 0 | 41,910 | 8.38% |
| 60,000 | 41,787 | 8.36% |
| 80,000 | 41,703 | 8.34% |
| 150,000 | 41,599 | 8.32% |
| 100,000 | 20,762 | 4.15% |
| 1,000,000 | 20,694 | 4.14% |

**Total games:** 500,000  
**Average prize:** 114,639.42 kr  

---

### StopPlayer Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 60,000 | 249,745 | 49.95% |
| 90,000 | 83,729 | 16.75% |
| 120,000 | 83,124 | 16.62% |
| 150,000 | 41,401 | 8.28% |
| 0 | 28,063 | 5.61% |
| 1,000,000 | 13,938 | 2.79% |

**Total games:** 500,000  
**Average prize:** 105,286.68 kr  

---

### RandomPlayer Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 60,000 | 144,374 | 28.87% |
| 40,000 | 74,867 | 14.97% |
| 20,000 | 52,631 | 10.53% |
| 0 | 46,398 | 9.28% |
| 90,000 | 41,693 | 8.34% |
| 120,000 | 41,521 | 8.30% |
| 1,000,000 | 23,008 | 4.60% |
| 150,000 | 20,626 | 4.13% |
| 80,000 | 19,207 | 3.84% |
| 30,000 | 17,328 | 3.47% |
| 100,000 | 9,602 | 1.92% |
| 50,000 | 8,745 | 1.75% |

**Total games:** 500,000  
**Average prize:** 102,000.76 kr  

---

### Agent Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 40,000 | 125,067 | 25.01% |
| 90,000 | 83,672 | 16.73% |
| 120,000 | 82,897 | 16.58% |
| 60,000 | 41,964 | 8.39% |
| 150,000 | 41,727 | 8.35% |
| 80,000 | 41,583 | 8.32% |
| 0 | 41,579 | 8.32% |
| 1,000,000 | 20,834 | 4.17% |
| 100,000 | 20,677 | 4.14% |

**Total games:** 500,000  
**Average prize:** 114,972.06 kr  

---

Sum sæst, so eru **Random** og **StopPlayer** teir vánaligastu, og **Agent** og **Conditional** eru áleið sama støði. Fyri at kanna hvat tann optimali policy sum agenturin endaði á, so gjørdi eg eitt script sigur nær man skal fara víðari. Tá er úrsliti soleiðis:

| Current Prize | Spin # | Optimal Action |
|---------------|--------|----------------|
| 40,000 | 2 | Stop |
| 60,000 | 1 | Spin again |
| 60,000 | 2 | Stop |
| 80,000 | 2 | Stop |
| 90,000 | 1 | Stop |
| 100,000 | 2 | Stop |
| 120,000 | 1 | Stop |
| 150,000 | 1 | Stop |

So hann endaði við akkurat sama policy sum **ConditionalPlayer**, við tað, at man skal bert fara víðari um man rakar $60.000$ fyrsta snarið. Annars skal man altíð steðga fyrstuferð.

Hetta er tó alt bert galdandi tá man koyrir alt í ein leypa. Eg vildi eisini kanna hvussu var um man deildi tað í teir tríggjar ymsu leyparnar á $333.333$kr. Tá vóru tølini soleiðis eftir trening:

## Fordeilt í tríggjar leypar

### ConditionalStop Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 40,000 | 125,756 | 25.15% |
| 90,000 | 83,528 | 16.71% |
| 120,000 | 83,089 | 16.62% |
| 333,333 | 62,024 | 12.40% |
| 150,000 | 41,758 | 8.35% |
| 60,000 | 41,681 | 8.34% |
| 80,000 | 41,568 | 8.31% |
| 100,000 | 20,596 | 4.12% |

**Total games:** 500,000  
**Average prize:** 114,685.37 kr  

---

### StopPlayer Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 60,000 | 250,034 | 50.01% |
| 120,000 | 83,699 | 16.74% |
| 90,000 | 83,314 | 16.66% |
| 333,333 | 41,556 | 8.31% |
| 150,000 | 41,397 | 8.28% |

**Total games:** 500,000  
**Average prize:** 105,211.43 kr  

---

### RandomPlayer Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 60,000 | 144,520 | 28.90% |
| 40,000 | 74,823 | 14.96% |
| 333,333 | 69,061 | 13.81% |
| 20,000 | 52,528 | 10.51% |
| 90,000 | 41,734 | 8.35% |
| 120,000 | 41,570 | 8.31% |
| 150,000 | 20,804 | 4.16% |
| 80,000 | 18,999 | 3.80% |
| 30,000 | 17,531 | 3.51% |
| 100,000 | 9,544 | 1.91% |
| 50,000 | 8,886 | 1.78% |

**Total games:** 500,000  
**Average prize:** 102,089.20 kr  

---

### Agent Results

| Prize (kr) | Count | Percent |
|------------|-------|---------|
| 40,000 | 125,234 | 25.05% |
| 120,000 | 83,248 | 16.65% |
| 90,000 | 83,100 | 16.62% |
| 333,333 | 62,626 | 12.53% |
| 60,000 | 41,763 | 8.35% |
| 150,000 | 41,751 | 8.35% |
| 80,000 | 41,576 | 8.32% |
| 100,000 | 20,702 | 4.14% |

**Total games:** 500,000  
**Average prize:** 115,036.28 kr  

---

Her sæst áleið tað sama sum áður, og aftur er sama úrslitið sum áður, at agenturin hevur akkurat sama policy sum **ConditionalStop**:

| Current Prize | Spin # | Optimal Action |
|---------------|--------|----------------|
| 40,000 | 2 | Stop |
| 60,000 | 1 | Spin again |
| 60,000 | 2 | Stop |
| 80,000 | 2 | Stop |
| 90,000 | 1 | Stop |
| 100,000 | 2 | Stop |
| 120,000 | 1 | Stop |
| 150,000 | 1 | Stop |

Tó legði eg til merkis, at hann kann finna uppá at loyva eitt snara uppaftur á $90.000$ fyrstu ferð, men tá ferð miðal talið eisini eitt sindur niður av tí.

## Niðurstøða

So niðurstøðan eg kann koma til við hesum programmið er, at tá man snarar fyri $1.000.000$kr ella $333.333$kr fordeilt í teir tríggjar leyparnar, so skal man bret snara 2. ferð, um rakar $60.000$kr fyrsta snar. Annars skal man steðga fyrstuferð, um man vil maksimera sítt úrslit.
