window.ODDS = {
 "updated": "2027-01-01 23:19",
 "value_threshold": 0.01,
 "strong_threshold": 0.02,
 "check_threshold": 0.1,
 "kelly_fraction": 0.25,
 "kelly_cap": 0.02,
 "track": {
  "n": 28,
  "clv": 0.04341844774155227,
  "roi": -0.20607142857142854
 },
 "calibration": [
  {
   "bucket": "under 0 %",
   "n": 98,
   "clv": -0.02293291812165374,
   "se": 0.008607285126768276
  },
  {
   "bucket": "0–1 %",
   "n": 21,
   "clv": 0.01687205341536095,
   "se": 0.014258150880966977
  },
  {
   "bucket": "1–2 %",
   "n": 19,
   "clv": 0.02794283972447621,
   "se": 0.013617366430657722
  },
  {
   "bucket": "minst 2 %",
   "n": 9,
   "clv": 0.07608917577760173,
   "se": 0.03945813152097986
  }
 ],
 "accuracy": {
  "n": 147,
  "market": 0.987050872444119,
  "elo": 1.0005274460712381
 },
 "pending": 21,
 "backtest": {
  "seasons": "2025/26–2026/27",
  "matches": 3337,
  "thresholds": [
   {
    "threshold": 0.01,
    "n": 227,
    "clv": 0.04530865836821286,
    "se": 0.007652246809651413,
    "roi": 0.12678414096916304
   },
   {
    "threshold": 0.02,
    "n": 99,
    "clv": 0.07913524107662513,
    "se": 0.014301469284087933,
    "roi": 0.4494949494949495
   }
  ],
  "buckets": [
   {
    "bucket": "under 0 %",
    "n": 2716,
    "clv": -0.01505362731220605,
    "se": 0.0013513700777649878
   },
   {
    "bucket": "0–1 %",
    "n": 394,
    "clv": 0.00675574671211287,
    "se": 0.0033163506166488913
   },
   {
    "bucket": "1–2 %",
    "n": 128,
    "clv": 0.019145910804675263,
    "se": 0.0070972108705983595
   },
   {
    "bucket": "minst 2 %",
    "n": 99,
    "clv": 0.07913524107662513,
    "se": 0.014301469284087933
   }
  ]
 },
 "long_backtest": {
  "seasons": "2015/16–2024/25",
  "matches": 35675,
  "thresholds": [
   {
    "threshold": 0.01,
    "n": 13571,
    "clv": 0.023692487329346815,
    "se": 0.0008749650642072911,
    "roi": 0.015194164026232406,
    "roi_se": 0.013704442400324559
   },
   {
    "threshold": 0.02,
    "n": 6498,
    "clv": 0.03849138006333785,
    "se": 0.0014700397527128654,
    "roi": 0.002571560480147739,
    "roi_se": 0.022034847972286414
   },
   {
    "threshold": 0.05,
    "n": 1172,
    "clv": 0.08456647866255819,
    "se": 0.004490665600588665,
    "roi": 0.056561433447098956,
    "roi_se": 0.06469247714779006
   }
  ]
 },
 "leagues": [
  {
   "code": "E0",
   "name": "Premier League",
   "matches": [
    {
     "id": "E0_20270101_Leeds_Everton",
     "date": "2027-01-01",
     "time": "21:00",
     "home": "Leeds",
     "away": "Everton",
     "fair": [
      0.529,
      0.2691,
      0.2019
     ],
     "elo": [
      0.5741,
      0.2374,
      0.1884
     ],
     "avg": [
      1.84,
      3.5,
      4.6
     ],
     "best": [
      1.87,
      3.6,
      4.9
     ],
     "books": [
      "Hajper",
      "Hajper",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0107,
     "margin": 0.0478,
     "book_sum": 1.0166,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4405,
       0.5595
      ],
      "avg": [
       2.12,
       1.7
      ],
      "best": [
       2.19,
       1.75
      ],
      "books": [
       "Betsson",
       "Svenska Spel"
      ],
      "pick": null,
      "value": -0.0209,
      "stake": 0.0,
      "check": false,
      "n_books": 18,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270102_Arsenal_Ipswich",
     "date": "2027-01-02",
     "time": "16:00",
     "home": "Arsenal",
     "away": "Ipswich",
     "fair": [
      0.8595,
      0.0972,
      0.0433
     ],
     "elo": [
      0.8563,
      0.1138,
      0.0299
     ],
     "avg": [
      1.15,
      8.37,
      17.51
     ],
     "best": [
      1.17,
      9.0,
      21.0
     ],
     "books": [
      "CampoBet",
      "Nya Expekt",
      "Nordic Bet"
     ],
     "pick": null,
     "value": 0.0056,
     "margin": 0.0477,
     "book_sum": 1.0134,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20270102_Bournemouth_Aston Villa",
     "date": "2027-01-02",
     "time": "18:30",
     "home": "Bournemouth",
     "away": "Aston Villa",
     "fair": [
      0.4325,
      0.2548,
      0.3127
     ],
     "elo": [
      0.4188,
      0.2644,
      0.3168
     ],
     "avg": [
      2.22,
      3.66,
      3.02
     ],
     "best": [
      2.3,
      3.8,
      3.1
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0054,
     "margin": 0.0556,
     "book_sum": 1.0205,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.603,
       0.397
      ],
      "avg": [
       1.59,
       2.35
      ],
      "best": [
       1.62,
       2.4
      ],
      "books": [
       "Unibet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0231,
      "stake": 0.0,
      "check": false,
      "n_books": 10,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270102_Brentford_Crystal Palace",
     "date": "2027-01-02",
     "time": "16:00",
     "home": "Brentford",
     "away": "Crystal Palace",
     "fair": [
      0.6194,
      0.2132,
      0.1674
     ],
     "elo": [
      0.6557,
      0.2119,
      0.1324
     ],
     "avg": [
      1.57,
      4.3,
      5.41
     ],
     "best": [
      1.61,
      4.5,
      5.75
     ],
     "books": [
      "Unibet",
      "Nya Expekt",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0028,
     "margin": 0.0534,
     "book_sum": 1.0173,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.6077,
       0.3923
      ],
      "avg": [
       1.57,
       2.34
      ],
      "best": [
       1.6,
       2.39
      ],
      "books": [
       "Unibet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0276,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270102_Brighton_Man United",
     "date": "2027-01-02",
     "time": "13:30",
     "home": "Brighton",
     "away": "Man United",
     "fair": [
      0.5453,
      0.2271,
      0.2276
     ],
     "elo": [
      0.5725,
      0.2379,
      0.1896
     ],
     "avg": [
      1.78,
      4.09,
      4.08
     ],
     "best": [
      1.83,
      4.4,
      4.2
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "CampoBet"
     ],
     "pick": null,
     "value": -0.0009,
     "margin": 0.0518,
     "book_sum": 1.0118,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20270102_Liverpool_Coventry",
     "date": "2027-01-02",
     "time": "16:00",
     "home": "Liverpool",
     "away": "Coventry",
     "fair": [
      0.7966,
      0.1268,
      0.0766
     ],
     "elo": [
      0.7443,
      0.1752,
      0.0804
     ],
     "avg": [
      1.24,
      6.79,
      10.85
     ],
     "best": [
      1.25,
      7.5,
      12.51
     ],
     "books": [
      "CampoBet",
      "Nya Expekt",
      "Betsson"
     ],
     "pick": null,
     "value": -0.0043,
     "margin": 0.0491,
     "book_sum": 1.0133,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20270102_Nott'm Forest_Fulham",
     "date": "2027-01-02",
     "time": "16:00",
     "home": "Nott'm Forest",
     "away": "Fulham",
     "fair": [
      0.5173,
      0.2645,
      0.2182
     ],
     "elo": [
      0.5097,
      0.2521,
      0.2382
     ],
     "avg": [
      1.87,
      3.54,
      4.25
     ],
     "best": [
      1.93,
      3.7,
      4.6
     ],
     "books": [
      "CampoBet",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": 0.0036,
     "margin": 0.0523,
     "book_sum": 1.0058,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4768,
       0.5232
      ],
      "avg": [
       1.98,
       1.81
      ],
      "best": [
       2.0,
       1.83
      ],
      "books": [
       "Unibet",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0425,
      "stake": 0.0,
      "check": false,
      "n_books": 19,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270102_Sunderland_Hull",
     "date": "2027-01-02",
     "time": "16:00",
     "home": "Sunderland",
     "away": "Hull",
     "fair": [
      0.4784,
      0.2902,
      0.2313
     ],
     "elo": [
      0.4123,
      0.2649,
      0.3228
     ],
     "avg": [
      2.02,
      3.25,
      4.03
     ],
     "best": [
      2.1,
      3.4,
      4.2
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": 0.0047,
     "margin": 0.0515,
     "book_sum": 1.0084,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.3988,
       0.6012
      ],
      "avg": [
       2.31,
       1.59
      ],
      "best": [
       2.39,
       1.63
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0201,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270103_Chelsea_Newcastle",
     "date": "2027-01-03",
     "time": "15:00",
     "home": "Chelsea",
     "away": "Newcastle",
     "fair": [
      0.5477,
      0.2304,
      0.222
     ],
     "elo": [
      0.4493,
      0.2614,
      0.2892
     ],
     "avg": [
      1.77,
      4.03,
      4.17
     ],
     "best": [
      1.83,
      4.3,
      4.6
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": "A",
     "value": 0.021,
     "margin": 0.0524,
     "book_sum": 0.9964,
     "arb": true,
     "check": false,
     "stake": 0.0015,
     "ou": {
      "fair": [
       0.6187,
       0.3813
      ],
      "avg": [
       1.55,
       2.4
      ],
      "best": [
       1.59,
       2.48
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0163,
      "stake": 0.0,
      "check": false,
      "n_books": 10,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270103_Man City_Tottenham",
     "date": "2027-01-03",
     "time": "17:30",
     "home": "Man City",
     "away": "Tottenham",
     "fair": [
      0.5842,
      0.2206,
      0.1952
     ],
     "elo": [
      0.6866,
      0.2003,
      0.1132
     ],
     "avg": [
      1.66,
      4.18,
      4.69
     ],
     "best": [
      1.7,
      4.4,
      5.2
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": "A",
     "value": 0.015,
     "margin": 0.0537,
     "book_sum": 1.0078,
     "arb": false,
     "check": false,
     "stake": 0.0009,
     "ou": {
      "fair": [
       0.6091,
       0.3909
      ],
      "avg": [
       1.56,
       2.33
      ],
      "best": [
       1.59,
       2.4
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0315,
      "stake": 0.0,
      "check": false,
      "n_books": 7,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270105_Arsenal_Brentford",
     "date": "2027-01-05",
     "time": "20:30",
     "home": "Arsenal",
     "away": "Brentford",
     "fair": [
      0.6338,
      0.2045,
      0.1616
     ],
     "elo": [
      0.6324,
      0.22,
      0.1476
     ],
     "avg": [
      1.53,
      4.38,
      5.46
     ],
     "best": [
      1.55,
      4.6,
      6.0
     ],
     "books": [
      "Hajper",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0176,
     "margin": 0.0654,
     "book_sum": 1.0292,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.6091,
       0.3909
      ],
      "avg": [
       1.56,
       2.33
      ],
      "best": [
       1.61,
       2.36
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0193,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270105_Brighton_Bournemouth",
     "date": "2027-01-05",
     "time": "20:30",
     "home": "Brighton",
     "away": "Bournemouth",
     "fair": [
      0.5677,
      0.2264,
      0.206
     ],
     "elo": [
      0.5084,
      0.2524,
      0.2392
     ],
     "avg": [
      1.7,
      4.02,
      4.39
     ],
     "best": [
      1.74,
      4.2,
      4.6
     ],
     "books": [
      "Svenska Spel",
      "CampoBet",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0122,
     "margin": 0.0653,
     "book_sum": 1.0302,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5886,
       0.4114
      ],
      "avg": [
       1.61,
       2.23
      ],
      "best": [
       1.64,
       2.29
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0348,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270105_Everton_Aston Villa",
     "date": "2027-01-05",
     "time": "20:30",
     "home": "Everton",
     "away": "Aston Villa",
     "fair": [
      0.3373,
      0.2664,
      0.3964
     ],
     "elo": [
      0.2906,
      0.2628,
      0.4465
     ],
     "avg": [
      2.78,
      3.48,
      2.39
     ],
     "best": [
      2.88,
      3.6,
      2.46
     ],
     "books": [
      "ATG",
      "ATG",
      "Betsson"
     ],
     "pick": null,
     "value": -0.0249,
     "margin": 0.065,
     "book_sum": 1.0315,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5468,
       0.4532
      ],
      "avg": [
       1.73,
       2.05
      ],
      "best": [
       1.74,
       2.11
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0438,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270105_Nott'm Forest_Hull",
     "date": "2027-01-05",
     "time": "20:30",
     "home": "Nott'm Forest",
     "away": "Hull",
     "fair": [
      0.6164,
      0.227,
      0.1566
     ],
     "elo": [
      0.4828,
      0.2568,
      0.2604
     ],
     "avg": [
      1.57,
      3.99,
      5.65
     ],
     "best": [
      1.61,
      4.15,
      6.5
     ],
     "books": [
      "Mr Green",
      "Nordic Bet",
      "ATG"
     ],
     "pick": "A",
     "value": 0.0177,
     "margin": 0.064,
     "book_sum": 1.0159,
     "arb": false,
     "check": false,
     "stake": 0.0008,
     "ou": {
      "fair": [
       0.5155,
       0.4845
      ],
      "avg": [
       1.82,
       1.93
      ],
      "best": [
       1.86,
       1.96
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0412,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270105_Sunderland_Liverpool",
     "date": "2027-01-05",
     "time": "21:15",
     "home": "Sunderland",
     "away": "Liverpool",
     "fair": [
      0.1901,
      0.2284,
      0.5814
     ],
     "elo": [
      0.2107,
      0.2474,
      0.5419
     ],
     "avg": [
      4.74,
      3.99,
      1.66
     ],
     "best": [
      5.0,
      4.2,
      1.73
     ],
     "books": [
      "Unibet",
      "CampoBet",
      "Unibet"
     ],
     "pick": null,
     "value": 0.0059,
     "margin": 0.0636,
     "book_sum": 1.0161,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5615,
       0.4385
      ],
      "avg": [
       1.69,
       2.11
      ],
      "best": [
       1.71,
       2.19
      ],
      "books": [
       "Unibet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0397,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270106_Crystal Palace_Chelsea",
     "date": "2027-01-06",
     "time": "20:30",
     "home": "Crystal Palace",
     "away": "Chelsea",
     "fair": [
      0.222,
      0.2395,
      0.5384
     ],
     "elo": [
      0.2678,
      0.2598,
      0.4724
     ],
     "avg": [
      4.09,
      3.81,
      1.79
     ],
     "best": [
      4.26,
      3.95,
      1.85
     ],
     "books": [
      "Betsson",
      "Nya Expekt",
      "ATG"
     ],
     "pick": null,
     "value": -0.0039,
     "margin": 0.0663,
     "book_sum": 1.0284,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.574,
       0.426
      ],
      "avg": [
       1.65,
       2.16
      ],
      "best": [
       1.67,
       2.23
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0415,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270106_Fulham_Tottenham",
     "date": "2027-01-06",
     "time": "20:30",
     "home": "Fulham",
     "away": "Tottenham",
     "fair": [
      0.2746,
      0.2618,
      0.4636
     ],
     "elo": [
      0.3762,
      0.2666,
      0.3572
     ],
     "avg": [
      3.37,
      3.52,
      2.06
     ],
     "best": [
      3.45,
      3.65,
      2.12
     ],
     "books": [
      "Nya Expekt",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0171,
     "margin": 0.0658,
     "book_sum": 1.0355,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5332,
       0.4668
      ],
      "avg": [
       1.77,
       2.0
      ],
      "best": [
       1.8,
       2.03
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0402,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270106_Ipswich_Coventry",
     "date": "2027-01-06",
     "time": "20:30",
     "home": "Ipswich",
     "away": "Coventry",
     "fair": [
      0.4504,
      0.2638,
      0.2858
     ],
     "elo": [
      0.3632,
      0.2667,
      0.3701
     ],
     "avg": [
      2.12,
      3.5,
      3.25
     ],
     "best": [
      2.17,
      3.6,
      3.4
     ],
     "books": [
      "ATG",
      "Nya Expekt",
      "ATG"
     ],
     "pick": null,
     "value": -0.0226,
     "margin": 0.0666,
     "book_sum": 1.0327,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5396,
       0.4604
      ],
      "avg": [
       1.75,
       2.02
      ],
      "best": [
       1.8,
       2.05
      ],
      "books": [
       "Betsson",
       "ATG"
      ],
      "pick": null,
      "value": -0.0286,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270106_Leeds_Man City",
     "date": "2027-01-06",
     "time": "21:15",
     "home": "Leeds",
     "away": "Man City",
     "fair": [
      0.2882,
      0.259,
      0.4528
     ],
     "elo": [
      0.2809,
      0.2617,
      0.4574
     ],
     "avg": [
      3.22,
      3.56,
      2.11
     ],
     "best": [
      3.4,
      3.75,
      2.18
     ],
     "books": [
      "ATG",
      "ATG",
      "Nya Expekt"
     ],
     "pick": null,
     "value": -0.0128,
     "margin": 0.0655,
     "book_sum": 1.0195,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5526,
       0.4474
      ],
      "avg": [
       1.71,
       2.07
      ],
      "best": [
       1.74,
       2.11
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0385,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "E0_20270107_Man United_Newcastle",
     "date": "2027-01-07",
     "time": "21:00",
     "home": "Man United",
     "away": "Newcastle",
     "fair": [
      0.4724,
      0.2443,
      0.2833
     ],
     "elo": [
      0.406,
      0.2653,
      0.3287
     ],
     "avg": [
      2.02,
      3.75,
      3.26
     ],
     "best": [
      2.14,
      3.95,
      3.4
     ],
     "books": [
      "ATG",
      "ATG",
      "Nordic Bet"
     ],
     "pick": "H",
     "value": 0.0109,
     "margin": 0.0683,
     "book_sum": 1.0146,
     "arb": false,
     "check": false,
     "stake": 0.0024,
     "ou": null
    }
   ],
   "odds_at": "2027-01-01 18:30",
   "track": {
    "n": 9,
    "clv": 0.028140278564309514,
    "roi": -0.06111111111111119
   }
  },
  {
   "code": "E1",
   "name": "Championship",
   "matches": [
    {
     "id": "E1_20270101_Birmingham_Portsmouth",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Birmingham",
     "away": "Portsmouth",
     "fair": [
      0.5438,
      0.2544,
      0.2018
     ],
     "elo": [
      0.4936,
      0.2656,
      0.2408
     ],
     "avg": [
      1.76,
      3.58,
      4.44
     ],
     "best": [
      1.83,
      3.8,
      4.7
     ],
     "books": [
      "Nya Expekt",
      "Nya Expekt",
      "ATG"
     ],
     "pick": null,
     "value": -0.0048,
     "margin": 0.0712,
     "book_sum": 1.0224,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4914,
       0.5086
      ],
      "avg": [
       1.87,
       1.82
      ],
      "best": [
       1.91,
       1.85
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.0591,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Bristol City_West Ham",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Bristol City",
     "away": "West Ham",
     "fair": [
      0.1794,
      0.2291,
      0.5915
     ],
     "elo": [
      0.2654,
      0.2703,
      0.4643
     ],
     "avg": [
      4.93,
      3.93,
      1.63
     ],
     "best": [
      5.36,
      4.2,
      1.67
     ],
     "books": [
      "Nordic Bet",
      "Nya Expekt",
      "Betinia"
     ],
     "pick": null,
     "value": -0.0121,
     "margin": 0.0718,
     "book_sum": 1.0235,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5578,
       0.4422
      ],
      "avg": [
       1.68,
       2.06
      ],
      "best": [
       1.71,
       2.1
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.0462,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Burnley_Sheffield United",
     "date": "2027-01-01",
     "time": "18:30",
     "home": "Burnley",
     "away": "Sheffield United",
     "fair": [
      0.3036,
      0.2732,
      0.4232
     ],
     "elo": [
      0.4211,
      0.2754,
      0.3035
     ],
     "avg": [
      3.04,
      3.36,
      2.23
     ],
     "best": [
      3.17,
      3.55,
      2.35
     ],
     "books": [
      "Nordic Bet",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0055,
     "margin": 0.0738,
     "book_sum": 1.0227,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20270101_Derby_Blackburn",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Derby",
     "away": "Blackburn",
     "fair": [
      0.413,
      0.2723,
      0.3146
     ],
     "elo": [
      0.4107,
      0.2762,
      0.3131
     ],
     "avg": [
      2.29,
      3.38,
      2.95
     ],
     "best": [
      2.4,
      3.5,
      3.1
     ],
     "books": [
      "BetMGM",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0087,
     "margin": 0.0724,
     "book_sum": 1.025,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4847,
       0.5153
      ],
      "avg": [
       1.9,
       1.8
      ],
      "best": [
       1.93,
       1.83
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.057,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Middlesbrough_Preston",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Middlesbrough",
     "away": "Preston",
     "fair": [
      0.7627,
      0.1479,
      0.0893
     ],
     "elo": [
      0.6084,
      0.2366,
      0.155
     ],
     "avg": [
      1.28,
      5.68,
      8.97
     ],
     "best": [
      1.32,
      6.4,
      11.0
     ],
     "books": [
      "Nya Expekt",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": 0.0068,
     "margin": 0.0695,
     "book_sum": 1.0047,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20270101_Millwall_Wolves",
     "date": "2027-01-01",
     "time": "13:30",
     "home": "Millwall",
     "away": "Wolves",
     "fair": [
      0.2703,
      0.2608,
      0.4689
     ],
     "elo": [
      0.3356,
      0.2775,
      0.3869
     ],
     "avg": [
      3.4,
      3.51,
      2.03
     ],
     "best": [
      3.7,
      3.7,
      2.15
     ],
     "books": [
      "ATG",
      "ATG",
      "BetMGM"
     ],
     "pick": null,
     "value": 0.0081,
     "margin": 0.0716,
     "book_sum": 1.0057,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5458,
       0.4542
      ],
      "avg": [
       1.71,
       2.01
      ],
      "best": [
       1.74,
       2.05
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.0504,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Norwich_Lincoln",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Norwich",
     "away": "Lincoln",
     "fair": [
      0.5966,
      0.2216,
      0.1818
     ],
     "elo": [
      0.5994,
      0.2395,
      0.1611
     ],
     "avg": [
      1.61,
      4.05,
      4.86
     ],
     "best": [
      1.67,
      4.2,
      5.3
     ],
     "books": [
      "CampoBet",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0038,
     "margin": 0.0719,
     "book_sum": 1.0256,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.6015,
       0.3985
      ],
      "avg": [
       1.57,
       2.25
      ],
      "best": [
       1.6,
       2.28
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.0376,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Southampton_Cardiff",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Southampton",
     "away": "Cardiff",
     "fair": [
      0.4905,
      0.2256,
      0.2839
     ],
     "elo": [
      0.5386,
      0.2562,
      0.2053
     ],
     "avg": [
      1.94,
      4.0,
      3.23
     ],
     "best": [
      2.05,
      4.2,
      3.5
     ],
     "books": [
      "Nya Expekt",
      "Nya Expekt",
      "Betinia"
     ],
     "pick": null,
     "value": 0.0056,
     "margin": 0.0755,
     "book_sum": 1.0116,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20270101_Swansea_Charlton",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Swansea",
     "away": "Charlton",
     "fair": [
      0.6286,
      0.2131,
      0.1583
     ],
     "elo": [
      0.5378,
      0.2564,
      0.2059
     ],
     "avg": [
      1.54,
      4.18,
      5.51
     ],
     "best": [
      1.6,
      4.5,
      6.0
     ],
     "books": [
      "ATG",
      "BetMGM",
      "ATG"
     ],
     "pick": null,
     "value": 0.0058,
     "margin": 0.071,
     "book_sum": 1.0139,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5455,
       0.4545
      ],
      "avg": [
       1.71,
       2.01
      ],
      "best": [
       1.74,
       2.05
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.0508,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Watford_QPR",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Watford",
     "away": "QPR",
     "fair": [
      0.3247,
      0.2684,
      0.407
     ],
     "elo": [
      0.3339,
      0.2774,
      0.3886
     ],
     "avg": [
      2.87,
      3.43,
      2.32
     ],
     "best": [
      3.0,
      3.6,
      2.45
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "BetMGM"
     ],
     "pick": null,
     "value": -0.003,
     "margin": 0.0702,
     "book_sum": 1.0193,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5458,
       0.4542
      ],
      "avg": [
       1.71,
       2.01
      ],
      "best": [
       1.74,
       2.05
      ],
      "books": [
       "Svenska Spel",
       "Svenska Spel"
      ],
      "pick": null,
      "value": -0.0504,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_West Brom_Stoke",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "West Brom",
     "away": "Stoke",
     "fair": [
      0.4296,
      0.2814,
      0.289
     ],
     "elo": [
      0.4531,
      0.2719,
      0.275
     ],
     "avg": [
      2.2,
      3.27,
      3.19
     ],
     "best": [
      2.3,
      3.4,
      3.4
     ],
     "books": [
      "Nya Expekt",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.012,
     "margin": 0.073,
     "book_sum": 1.023,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4542,
       0.5458
      ],
      "avg": [
       2.01,
       1.71
      ],
      "best": [
       2.05,
       1.74
      ],
      "books": [
       "ATG",
       "ATG"
      ],
      "pick": null,
      "value": -0.0504,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    },
    {
     "id": "E1_20270101_Wrexham_Bolton",
     "date": "2027-01-01",
     "time": "16:00",
     "home": "Wrexham",
     "away": "Bolton",
     "fair": [
      0.5026,
      0.2619,
      0.2355
     ],
     "elo": [
      0.5586,
      0.2512,
      0.1902
     ],
     "avg": [
      1.9,
      3.49,
      3.86
     ],
     "best": [
      2.02,
      3.7,
      4.25
     ],
     "books": [
      "Nya Expekt",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": "H",
     "value": 0.0152,
     "margin": 0.0715,
     "book_sum": 1.0006,
     "arb": false,
     "check": false,
     "stake": 0.0037,
     "ou": {
      "fair": [
       0.5211,
       0.4789
      ],
      "avg": [
       1.78,
       1.92
      ],
      "best": [
       1.81,
       1.95
      ],
      "books": [
       "Svenska Spel",
       "Svenska Spel"
      ],
      "pick": null,
      "value": -0.0568,
      "stake": 0.0,
      "check": false,
      "n_books": 5,
      "fetched": "2026-12-25 17:38"
     }
    }
   ],
   "odds_at": "2026-12-31 18:16",
   "track": {
    "n": 8,
    "clv": 0.012663596950664213,
    "roi": -0.34625000000000006
   }
  },
  {
   "code": "SP1",
   "name": "La Liga",
   "matches": [
    {
     "id": "SP1_20270102_Espanol_Barcelona",
     "date": "2027-01-02",
     "time": "21:00",
     "home": "Espanol",
     "away": "Barcelona",
     "fair": [
      0.054,
      0.1004,
      0.8456
     ],
     "elo": [
      0.0879,
      0.2248,
      0.6872
     ],
     "avg": [
      14.5,
      8.21,
      1.17
     ],
     "best": [
      18.0,
      9.0,
      1.2
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Mr Green"
     ],
     "pick": "A",
     "value": 0.0148,
     "margin": 0.0484,
     "book_sum": 1.0,
     "arb": false,
     "check": false,
     "stake": 0.0185,
     "ou": null
    },
    {
     "id": "SP1_20270102_Levante_Valencia",
     "date": "2027-01-02",
     "time": "16:15",
     "home": "Levante",
     "away": "Valencia",
     "fair": [
      0.3614,
      0.2865,
      0.3521
     ],
     "elo": [
      0.3758,
      0.2925,
      0.3317
     ],
     "avg": [
      2.64,
      3.29,
      2.71
     ],
     "best": [
      2.7,
      3.45,
      2.75
     ],
     "books": [
      "Hajper",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0115,
     "margin": 0.0519,
     "book_sum": 1.0239,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4717,
       0.5283
      ],
      "avg": [
       1.99,
       1.8
      ],
      "best": [
       2.09,
       1.87
      ],
      "books": [
       "Betsson",
       "Svenska Spel"
      ],
      "pick": null,
      "value": -0.0121,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270102_Sociedad_Osasuna",
     "date": "2027-01-02",
     "time": "18:30",
     "home": "Sociedad",
     "away": "Osasuna",
     "fair": [
      0.5914,
      0.2207,
      0.1879
     ],
     "elo": [
      0.5146,
      0.268,
      0.2174
     ],
     "avg": [
      1.65,
      4.19,
      4.88
     ],
     "best": [
      1.7,
      4.33,
      5.5
     ],
     "books": [
      "Nya Expekt",
      "Nya Expekt",
      "Svenska Spel"
     ],
     "pick": "A",
     "value": 0.0333,
     "margin": 0.0518,
     "book_sum": 1.001,
     "arb": false,
     "check": false,
     "stake": 0.0019,
     "ou": {
      "fair": [
       0.5978,
       0.4022
      ],
      "avg": [
       1.6,
       2.29
      ],
      "best": [
       1.63,
       2.41
      ],
      "books": [
       "Svenska Spel",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0256,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270102_Vallecano_Ath Madrid",
     "date": "2027-01-02",
     "time": "14:00",
     "home": "Vallecano",
     "away": "Ath Madrid",
     "fair": [
      0.1925,
      0.2322,
      0.5753
     ],
     "elo": [
      0.2282,
      0.2868,
      0.4849
     ],
     "avg": [
      4.79,
      4.01,
      1.69
     ],
     "best": [
      5.1,
      4.2,
      1.75
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Nya Expekt"
     ],
     "pick": null,
     "value": 0.0068,
     "margin": 0.049,
     "book_sum": 1.0056,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5673,
       0.4327
      ],
      "avg": [
       1.68,
       2.15
      ],
      "best": [
       1.73,
       2.23
      ],
      "books": [
       "Betsson",
       "Svenska Spel"
      ],
      "pick": null,
      "value": -0.0185,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270103_Celta_La Coruna",
     "date": "2027-01-03",
     "time": "21:00",
     "home": "Celta",
     "away": "La Coruna",
     "fair": [
      0.5062,
      0.2676,
      0.2263
     ],
     "elo": [
      0.5281,
      0.2644,
      0.2075
     ],
     "avg": [
      1.91,
      3.5,
      4.11
     ],
     "best": [
      1.98,
      3.65,
      4.35
     ],
     "books": [
      "Nya Expekt",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": 0.0022,
     "margin": 0.052,
     "book_sum": 1.0089,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4629,
       0.5371
      ],
      "avg": [
       2.03,
       1.77
      ],
      "best": [
       2.09,
       1.77
      ],
      "books": [
       "Betsson",
       "Svenska Spel"
      ],
      "pick": null,
      "value": -0.0326,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270103_Malaga_Elche",
     "date": "2027-01-03",
     "time": "18:30",
     "home": "Malaga",
     "away": "Elche",
     "fair": [
      0.3815,
      0.2681,
      0.3504
     ],
     "elo": [
      0.2884,
      0.294,
      0.4176
     ],
     "avg": [
      2.5,
      3.5,
      2.71
     ],
     "best": [
      2.55,
      3.6,
      2.85
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0014,
     "margin": 0.054,
     "book_sum": 1.0208,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.547,
       0.453
      ],
      "avg": [
       1.74,
       2.06
      ],
      "best": [
       1.79,
       2.1
      ],
      "books": [
       "Svenska Spel",
       "Nya Expekt"
      ],
      "pick": null,
      "value": -0.0209,
      "stake": 0.0,
      "check": false,
      "n_books": 16,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270103_Real Madrid_Getafe",
     "date": "2027-01-03",
     "time": "16:15",
     "home": "Real Madrid",
     "away": "Getafe",
     "fair": [
      0.9129,
      0.0612,
      0.0259
     ],
     "elo": [
      0.8211,
      0.1363,
      0.0426
     ],
     "avg": [
      1.08,
      11.85,
      25.39
     ],
     "best": [
      1.1,
      14.0,
      31.0
     ],
     "books": [
      "Betinia",
      "Svenska Spel",
      "Nordic Bet"
     ],
     "pick": null,
     "value": 0.0042,
     "margin": 0.0463,
     "book_sum": 1.0128,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "SP1_20270103_Santander_Ath Bilbao",
     "date": "2027-01-03",
     "time": "18:30",
     "home": "Santander",
     "away": "Ath Bilbao",
     "fair": [
      0.2156,
      0.2159,
      0.5685
     ],
     "elo": [
      0.3087,
      0.2948,
      0.3965
     ],
     "avg": [
      4.28,
      4.27,
      1.71
     ],
     "best": [
      4.7,
      4.4,
      1.75
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Nya Expekt"
     ],
     "pick": "H",
     "value": 0.0133,
     "margin": 0.054,
     "book_sum": 1.0115,
     "arb": false,
     "check": false,
     "stake": 0.0009,
     "ou": null
    },
    {
     "id": "SP1_20270103_Villarreal_Sevilla",
     "date": "2027-01-03",
     "time": "14:00",
     "home": "Villarreal",
     "away": "Sevilla",
     "fair": [
      0.508,
      0.2409,
      0.2511
     ],
     "elo": [
      0.5852,
      0.2468,
      0.1679
     ],
     "avg": [
      1.9,
      3.87,
      3.72
     ],
     "best": [
      1.98,
      3.95,
      4.0
     ],
     "books": [
      "Nya Expekt",
      "Svenska Spel",
      "Betinia"
     ],
     "pick": null,
     "value": 0.0058,
     "margin": 0.0533,
     "book_sum": 1.0082,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.6077,
       0.3923
      ],
      "avg": [
       1.58,
       2.36
      ],
      "best": [
       1.58,
       2.42
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0398,
      "stake": 0.0,
      "check": false,
      "n_books": 9,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270104_Betis_Alaves",
     "date": "2027-01-04",
     "time": "21:00",
     "home": "Betis",
     "away": "Alaves",
     "fair": [
      0.58,
      0.2241,
      0.1958
     ],
     "elo": [
      0.5702,
      0.2518,
      0.178
     ],
     "avg": [
      1.67,
      4.11,
      4.67
     ],
     "best": [
      1.74,
      4.2,
      4.9
     ],
     "books": [
      "Svenska Spel",
      "Betinia",
      "Svenska Spel"
     ],
     "pick": null,
     "value": 0.0093,
     "margin": 0.0554,
     "book_sum": 1.0169,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5871,
       0.4129
      ],
      "avg": [
       1.62,
       2.23
      ],
      "best": [
       1.68,
       2.32
      ],
      "books": [
       "Svenska Spel",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0136,
      "stake": 0.0,
      "check": false,
      "n_books": 14,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "SP1_20270108_Elche_Getafe",
     "date": "2027-01-08",
     "time": "21:00",
     "home": "Elche",
     "away": "Getafe",
     "fair": [
      0.4104,
      0.2955,
      0.2941
     ],
     "elo": [
      0.4465,
      0.283,
      0.2705
     ],
     "avg": [
      2.32,
      3.16,
      3.18
     ],
     "best": [
      2.38,
      3.25,
      3.3
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0232,
     "margin": 0.0617,
     "book_sum": 1.0309,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4105,
       0.5895
      ],
      "avg": [
       2.24,
       1.61
      ],
      "best": [
       2.36,
       1.65
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0273,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2027-01-01 18:30"
     }
    }
   ],
   "odds_at": "2027-01-01 18:30",
   "track": {
    "n": 0,
    "clv": null,
    "roi": null
   }
  },
  {
   "code": "I1",
   "name": "Serie A",
   "matches": [
    {
     "id": "I1_20270102_Cagliari_Genoa",
     "date": "2027-01-02",
     "time": "12:30",
     "home": "Cagliari",
     "away": "Genoa",
     "fair": [
      0.3533,
      0.314,
      0.3327
     ],
     "elo": [
      0.3883,
      0.2841,
      0.3276
     ],
     "avg": [
      2.69,
      3.01,
      2.85
     ],
     "best": [
      2.75,
      3.15,
      2.95
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": -0.011,
     "margin": 0.0544,
     "book_sum": 1.0201,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.3772,
       0.6228
      ],
      "avg": [
       2.42,
       1.54
      ],
      "best": [
       2.47,
       1.56
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0284,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270102_Fiorentina_Lazio",
     "date": "2027-01-02",
     "time": "15:00",
     "home": "Fiorentina",
     "away": "Lazio",
     "fair": [
      0.2754,
      0.246,
      0.4786
     ],
     "elo": [
      0.1462,
      0.2308,
      0.623
     ],
     "avg": [
      3.39,
      3.77,
      2.01
     ],
     "best": [
      3.75,
      3.9,
      2.05
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Betinia"
     ],
     "pick": "H",
     "value": 0.0326,
     "margin": 0.0585,
     "book_sum": 1.0109,
     "arb": false,
     "check": false,
     "stake": 0.003,
     "ou": {
      "fair": [
       0.6032,
       0.3968
      ],
      "avg": [
       1.58,
       2.32
      ],
      "best": [
       1.6,
       2.4
      ],
      "books": [
       "Unibet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0349,
      "stake": 0.0,
      "check": false,
      "n_books": 12,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270102_Monza_Milan",
     "date": "2027-01-02",
     "time": "20:45",
     "home": "Monza",
     "away": "Milan",
     "fair": [
      0.2177,
      0.248,
      0.5344
     ],
     "elo": [
      0.1354,
      0.2245,
      0.6401
     ],
     "avg": [
      4.24,
      3.74,
      1.81
     ],
     "best": [
      4.8,
      4.0,
      1.88
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Nya Expekt"
     ],
     "pick": "H",
     "value": 0.0448,
     "margin": 0.0557,
     "book_sum": 0.9902,
     "arb": true,
     "check": false,
     "stake": 0.0029,
     "ou": {
      "fair": [
       0.5397,
       0.4603
      ],
      "avg": [
       1.76,
       2.03
      ],
      "best": [
       1.78,
       2.08
      ],
      "books": [
       "Betsson",
       "Nya Expekt"
      ],
      "pick": null,
      "value": -0.0393,
      "stake": 0.0,
      "check": false,
      "n_books": 18,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270102_Roma_Frosinone",
     "date": "2027-01-02",
     "time": "18:00",
     "home": "Roma",
     "away": "Frosinone",
     "fair": [
      0.6827,
      0.1613,
      0.156
     ],
     "elo": [
      0.6561,
      0.2282,
      0.1156
     ],
     "avg": [
      1.43,
      5.51,
      5.68
     ],
     "best": [
      1.47,
      5.8,
      7.0
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": "A",
     "value": 0.0923,
     "margin": 0.0574,
     "book_sum": 0.9955,
     "arb": true,
     "check": false,
     "stake": 0.0038,
     "ou": null
    },
    {
     "id": "I1_20270102_Torino_Venezia",
     "date": "2027-01-02",
     "time": "15:00",
     "home": "Torino",
     "away": "Venezia",
     "fair": [
      0.4209,
      0.2889,
      0.2903
     ],
     "elo": [
      0.5905,
      0.2509,
      0.1586
     ],
     "avg": [
      2.28,
      3.26,
      3.24
     ],
     "best": [
      2.35,
      3.45,
      3.35
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Betsson"
     ],
     "pick": null,
     "value": -0.0035,
     "margin": 0.0547,
     "book_sum": 1.0139,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4741,
       0.5259
      ],
      "avg": [
       1.98,
       1.8
      ],
      "best": [
       2.03,
       1.85
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0271,
      "stake": 0.0,
      "check": false,
      "n_books": 19,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270103_Bologna_Juventus",
     "date": "2027-01-03",
     "time": "20:45",
     "home": "Bologna",
     "away": "Juventus",
     "fair": [
      0.2372,
      0.2794,
      0.4834
     ],
     "elo": [
      0.3548,
      0.2839,
      0.3613
     ],
     "avg": [
      3.92,
      3.35,
      1.99
     ],
     "best": [
      4.1,
      3.45,
      2.07
     ],
     "books": [
      "ATG",
      "Nya Expekt",
      "ATG"
     ],
     "pick": null,
     "value": 0.0007,
     "margin": 0.0553,
     "book_sum": 1.0168,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4384,
       0.5616
      ],
      "avg": [
       2.12,
       1.69
      ],
      "best": [
       2.2,
       1.73
      ],
      "books": [
       "ATG",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0284,
      "stake": 0.0,
      "check": false,
      "n_books": 18,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270103_Como_Lecce",
     "date": "2027-01-03",
     "time": "15:00",
     "home": "Como",
     "away": "Lecce",
     "fair": [
      0.7829,
      0.138,
      0.079
     ],
     "elo": [
      0.7457,
      0.1878,
      0.0666
     ],
     "avg": [
      1.25,
      6.2,
      10.37
     ],
     "best": [
      1.27,
      6.5,
      12.0
     ],
     "books": [
      "Betinia",
      "Unibet",
      "Betsson"
     ],
     "pick": null,
     "value": -0.0057,
     "margin": 0.0557,
     "book_sum": 1.0246,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "I1_20270103_Inter_Sassuolo",
     "date": "2027-01-03",
     "time": "12:30",
     "home": "Inter",
     "away": "Sassuolo",
     "fair": [
      0.7976,
      0.1232,
      0.0792
     ],
     "elo": [
      0.7932,
      0.1615,
      0.0453
     ],
     "avg": [
      1.23,
      6.9,
      10.38
     ],
     "best": [
      1.26,
      7.1,
      12.5
     ],
     "books": [
      "Nya Expekt",
      "Betsson",
      "ATG"
     ],
     "pick": null,
     "value": 0.005,
     "margin": 0.0529,
     "book_sum": 1.0145,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "I1_20270103_Parma_Napoli",
     "date": "2027-01-03",
     "time": "18:00",
     "home": "Parma",
     "away": "Napoli",
     "fair": [
      0.1185,
      0.1866,
      0.6949
     ],
     "elo": [
      0.1727,
      0.2441,
      0.5832
     ],
     "avg": [
      7.37,
      4.82,
      1.41
     ],
     "best": [
      8.5,
      5.1,
      1.44
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Nya Expekt"
     ],
     "pick": null,
     "value": 0.007,
     "margin": 0.0546,
     "book_sum": 1.0082,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.587,
       0.413
      ],
      "avg": [
       1.62,
       2.23
      ],
      "best": [
       1.65,
       2.28
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0315,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270103_Udinese_Atalanta",
     "date": "2027-01-03",
     "time": "15:00",
     "home": "Udinese",
     "away": "Atalanta",
     "fair": [
      0.2782,
      0.2573,
      0.4645
     ],
     "elo": [
      0.245,
      0.269,
      0.486
     ],
     "avg": [
      3.36,
      3.62,
      2.07
     ],
     "best": [
      3.5,
      3.8,
      2.15
     ],
     "books": [
      "Betinia",
      "ATG",
      "Nya Expekt"
     ],
     "pick": null,
     "value": -0.0013,
     "margin": 0.0566,
     "book_sum": 1.014,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5905,
       0.4095
      ],
      "avg": [
       1.61,
       2.25
      ],
      "best": [
       1.63,
       2.32
      ],
      "books": [
       "ATG",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0375,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270105_Genoa_Monza",
     "date": "2027-01-05",
     "time": "18:30",
     "home": "Genoa",
     "away": "Monza",
     "fair": [
      0.4125,
      0.2828,
      0.3047
     ],
     "elo": [
      0.4629,
      0.2785,
      0.2586
     ],
     "avg": [
      2.3,
      3.29,
      3.07
     ],
     "best": [
      2.38,
      3.45,
      3.45
     ],
     "books": [
      "Betsson",
      "Unibet",
      "Unibet"
     ],
     "pick": "A",
     "value": 0.0511,
     "margin": 0.0642,
     "book_sum": 0.9999,
     "arb": true,
     "check": false,
     "stake": 0.0052,
     "ou": {
      "fair": [
       0.4523,
       0.5477
      ],
      "avg": [
       2.05,
       1.72
      ],
      "best": [
       2.09,
       1.76
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0361,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270105_Milan_Fiorentina",
     "date": "2027-01-05",
     "time": "20:45",
     "home": "Milan",
     "away": "Fiorentina",
     "fair": [
      0.5507,
      0.2372,
      0.2121
     ],
     "elo": [
      0.6968,
      0.2113,
      0.092
     ],
     "avg": [
      1.75,
      3.86,
      4.28
     ],
     "best": [
      1.82,
      4.0,
      4.6
     ],
     "books": [
      "Unibet",
      "Betinia",
      "Betsson"
     ],
     "pick": null,
     "value": 0.0023,
     "margin": 0.0642,
     "book_sum": 1.0168,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.548,
       0.452
      ],
      "avg": [
       1.72,
       2.05
      ],
      "best": [
       1.76,
       2.09
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0355,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270105_Venezia_Roma",
     "date": "2027-01-05",
     "time": "18:30",
     "home": "Venezia",
     "away": "Roma",
     "fair": [
      0.1515,
      0.1992,
      0.6493
     ],
     "elo": [
      0.0858,
      0.1877,
      0.7266
     ],
     "avg": [
      5.78,
      4.48,
      1.49
     ],
     "best": [
      6.4,
      4.7,
      1.53
     ],
     "books": [
      "Unibet",
      "Nya Expekt",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0066,
     "margin": 0.0656,
     "book_sum": 1.0226,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.6143,
       0.3857
      ],
      "avg": [
       1.57,
       2.42
      ],
      "best": [
       1.55,
       2.48
      ],
      "books": [
       "Nordic Bet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0434,
      "stake": 0.0,
      "check": false,
      "n_books": 6,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270106_Atalanta_Como",
     "date": "2027-01-06",
     "time": "18:00",
     "home": "Atalanta",
     "away": "Como",
     "fair": [
      0.3009,
      0.2444,
      0.4547
     ],
     "elo": [
      0.3027,
      0.2797,
      0.4176
     ],
     "avg": [
      3.09,
      3.76,
      2.1
     ],
     "best": [
      3.25,
      3.95,
      2.15
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Nordic Bet"
     ],
     "pick": null,
     "value": -0.0221,
     "margin": 0.0658,
     "book_sum": 1.026,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "I1_20270106_Frosinone_Bologna",
     "date": "2027-01-06",
     "time": "15:00",
     "home": "Frosinone",
     "away": "Bologna",
     "fair": [
      0.4077,
      0.248,
      0.3443
     ],
     "elo": [
      0.3129,
      0.2809,
      0.4062
     ],
     "avg": [
      2.33,
      3.72,
      2.73
     ],
     "best": [
      2.38,
      3.8,
      2.88
     ],
     "books": [
      "888sport",
      "Betinia",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0085,
     "margin": 0.0637,
     "book_sum": 1.0305,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "I1_20270106_Juventus_Torino",
     "date": "2027-01-06",
     "time": "12:30",
     "home": "Juventus",
     "away": "Torino",
     "fair": [
      0.6546,
      0.2092,
      0.1362
     ],
     "elo": [
      0.6143,
      0.2433,
      0.1424
     ],
     "avg": [
      1.48,
      4.29,
      6.41
     ],
     "best": [
      1.5,
      4.5,
      7.0
     ],
     "books": [
      "888sport",
      "Betinia",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0181,
     "margin": 0.0628,
     "book_sum": 1.0317,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5137,
       0.4863
      ],
      "avg": [
       1.83,
       1.92
      ],
      "best": [
       1.86,
       1.96
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0446,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270106_Lazio_Inter",
     "date": "2027-01-06",
     "time": "20:45",
     "home": "Lazio",
     "away": "Inter",
     "fair": [
      0.3577,
      0.2555,
      0.3868
     ],
     "elo": [
      0.3106,
      0.2807,
      0.4087
     ],
     "avg": [
      2.64,
      3.62,
      2.45
     ],
     "best": [
      2.85,
      3.75,
      2.52
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Nordic Bet"
     ],
     "pick": "H",
     "value": 0.0193,
     "margin": 0.0637,
     "book_sum": 1.0144,
     "arb": false,
     "check": false,
     "stake": 0.0026,
     "ou": {
      "fair": [
       0.6056,
       0.3944
      ],
      "avg": [
       1.57,
       2.32
      ],
      "best": [
       1.6,
       2.48
      ],
      "books": [
       "Unibet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0219,
      "stake": 0.0,
      "check": false,
      "n_books": 7,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270106_Lecce_Parma",
     "date": "2027-01-06",
     "time": "15:00",
     "home": "Lecce",
     "away": "Parma",
     "fair": [
      0.478,
      0.2745,
      0.2476
     ],
     "elo": [
      0.4097,
      0.2833,
      0.3069
     ],
     "avg": [
      2.0,
      3.38,
      3.73
     ],
     "best": [
      2.06,
      3.5,
      3.8
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Betinia"
     ],
     "pick": null,
     "value": -0.0154,
     "margin": 0.0627,
     "book_sum": 1.0343,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4613,
       0.5387
      ],
      "avg": [
       2.01,
       1.75
      ],
      "best": [
       2.07,
       1.78
      ],
      "books": [
       "Unibet",
       "Betsson"
      ],
      "pick": null,
      "value": -0.041,
      "stake": 0.0,
      "check": false,
      "n_books": 14,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270107_Napoli_Cagliari",
     "date": "2027-01-07",
     "time": "20:45",
     "home": "Napoli",
     "away": "Cagliari",
     "fair": [
      0.6971,
      0.1881,
      0.1148
     ],
     "elo": [
      0.6595,
      0.2269,
      0.1136
     ],
     "avg": [
      1.4,
      4.7,
      7.43
     ],
     "best": [
      1.43,
      4.9,
      8.0
     ],
     "books": [
      "Unibet",
      "Betsson",
      "Betsson"
     ],
     "pick": null,
     "value": -0.0032,
     "margin": 0.0632,
     "book_sum": 1.0284,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5593,
       0.4407
      ],
      "avg": [
       1.69,
       2.1
      ],
      "best": [
       1.71,
       2.16
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0437,
      "stake": 0.0,
      "check": false,
      "n_books": 14,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "I1_20270107_Sassuolo_Udinese",
     "date": "2027-01-07",
     "time": "18:30",
     "home": "Sassuolo",
     "away": "Udinese",
     "fair": [
      0.4279,
      0.2703,
      0.3018
     ],
     "elo": [
      0.41,
      0.2833,
      0.3067
     ],
     "avg": [
      2.22,
      3.43,
      3.09
     ],
     "best": [
      2.25,
      3.55,
      3.25
     ],
     "books": [
      "Nordic Bet",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0192,
     "margin": 0.065,
     "book_sum": 1.0338,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5021,
       0.4979
      ],
      "avg": [
       1.87,
       1.88
      ],
      "best": [
       1.91,
       1.91
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0411,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    }
   ],
   "odds_at": "2027-01-01 18:30",
   "track": {
    "n": 0,
    "clv": null,
    "roi": null
   }
  },
  {
   "code": "D1",
   "name": "Bundesliga",
   "matches": [],
   "odds_at": "2026-12-20 16:17",
   "track": {
    "n": 2,
    "clv": 0.0821846306402304,
    "roi": 0.615
   }
  },
  {
   "code": "F1",
   "name": "Ligue 1",
   "matches": [
    {
     "id": "F1_20270102_Brest_Marseille",
     "date": "2027-01-02",
     "time": "17:00",
     "home": "Brest",
     "away": "Marseille",
     "fair": [
      0.3514,
      0.265,
      0.3836
     ],
     "elo": [
      0.3111,
      0.2758,
      0.4131
     ],
     "avg": [
      2.69,
      3.52,
      2.48
     ],
     "best": [
      2.8,
      3.7,
      2.63
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": 0.0088,
     "margin": 0.0583,
     "book_sum": 1.0076,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5708,
       0.4292
      ],
      "avg": [
       1.67,
       2.17
      ],
      "best": [
       1.7,
       2.25
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0297,
      "stake": 0.0,
      "check": false,
      "n_books": 14,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270102_Lorient_Auxerre",
     "date": "2027-01-02",
     "time": "21:00",
     "home": "Lorient",
     "away": "Auxerre",
     "fair": [
      0.6016,
      0.2382,
      0.1602
     ],
     "elo": [
      0.5485,
      0.2498,
      0.2018
     ],
     "avg": [
      1.61,
      3.86,
      5.61
     ],
     "best": [
      1.67,
      4.1,
      6.0
     ],
     "books": [
      "Unibet",
      "Nya Expekt",
      "Nya Expekt"
     ],
     "pick": null,
     "value": 0.0047,
     "margin": 0.0565,
     "book_sum": 1.0094,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4676,
       0.5324
      ],
      "avg": [
       2.01,
       1.78
      ],
      "best": [
       2.06,
       1.83
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0257,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270102_Monaco_Nice",
     "date": "2027-01-02",
     "time": "21:00",
     "home": "Monaco",
     "away": "Nice",
     "fair": [
      0.501,
      0.2508,
      0.2482
     ],
     "elo": [
      0.5388,
      0.2522,
      0.209
     ],
     "avg": [
      1.92,
      3.71,
      3.74
     ],
     "best": [
      2.0,
      3.9,
      4.0
     ],
     "books": [
      "Nya Expekt",
      "ATG",
      "CampoBet"
     ],
     "pick": null,
     "value": 0.002,
     "margin": 0.057,
     "book_sum": 1.0064,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5851,
       0.4149
      ],
      "avg": [
       1.63,
       2.23
      ],
      "best": [
       1.65,
       2.28
      ],
      "books": [
       "Betsson",
       "ATG"
      ],
      "pick": null,
      "value": -0.0346,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270102_Toulouse_Angers",
     "date": "2027-01-02",
     "time": "21:00",
     "home": "Toulouse",
     "away": "Angers",
     "fair": [
      0.6585,
      0.1998,
      0.1417
     ],
     "elo": [
      0.6198,
      0.2285,
      0.1517
     ],
     "avg": [
      1.48,
      4.52,
      6.24
     ],
     "best": [
      1.52,
      4.8,
      6.6
     ],
     "books": [
      "CampoBet",
      "Nya Expekt",
      "Nordic Bet"
     ],
     "pick": null,
     "value": 0.0009,
     "margin": 0.0578,
     "book_sum": 1.0177,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5949,
       0.4051
      ],
      "avg": [
       1.6,
       2.27
      ],
      "best": [
       1.65,
       2.38
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0185,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270102_Troyes_Rennes",
     "date": "2027-01-02",
     "time": "21:00",
     "home": "Troyes",
     "away": "Rennes",
     "fair": [
      0.2651,
      0.2478,
      0.4872
     ],
     "elo": [
      0.1966,
      0.256,
      0.5475
     ],
     "avg": [
      3.52,
      3.75,
      1.98
     ],
     "best": [
      3.7,
      3.85,
      2.05
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Nya Expekt"
     ],
     "pick": null,
     "value": -0.0013,
     "margin": 0.0571,
     "book_sum": 1.0178,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.6029,
       0.3971
      ],
      "avg": [
       1.59,
       2.32
      ],
      "best": [
       1.62,
       2.41
      ],
      "books": [
       "Svenska Spel",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0233,
      "stake": 0.0,
      "check": false,
      "n_books": 11,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270103_Le Mans_Lyon",
     "date": "2027-01-03",
     "time": "15:00",
     "home": "Le Mans",
     "away": "Lyon",
     "fair": [
      0.2428,
      0.2662,
      0.4911
     ],
     "elo": [
      0.2548,
      0.2696,
      0.4757
     ],
     "avg": [
      3.83,
      3.51,
      1.96
     ],
     "best": [
      4.0,
      3.75,
      2.05
     ],
     "books": [
      "Unibet",
      "Unibet",
      "Nya Expekt"
     ],
     "pick": null,
     "value": 0.0067,
     "margin": 0.0548,
     "book_sum": 1.0045,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4977,
       0.5023
      ],
      "avg": [
       1.9,
       1.88
      ],
      "best": [
       1.93,
       1.91
      ],
      "books": [
       "Betsson",
       "Unibet"
      ],
      "pick": null,
      "value": -0.0394,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270103_Lens_Paris SG",
     "date": "2027-01-03",
     "time": "20:45",
     "home": "Lens",
     "away": "Paris SG",
     "fair": [
      0.1881,
      0.2058,
      0.6061
     ],
     "elo": [
      0.2298,
      0.2647,
      0.5054
     ],
     "avg": [
      4.82,
      4.43,
      1.6
     ],
     "best": [
      5.05,
      4.6,
      1.66
     ],
     "books": [
      "Nordic Bet",
      "Nya Expekt",
      "ATG"
     ],
     "pick": null,
     "value": 0.0062,
     "margin": 0.0575,
     "book_sum": 1.0178,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "F1_20270103_Lille_Strasbourg",
     "date": "2027-01-03",
     "time": "17:15",
     "home": "Lille",
     "away": "Strasbourg",
     "fair": [
      0.5122,
      0.2599,
      0.2279
     ],
     "elo": [
      0.5463,
      0.2503,
      0.2034
     ],
     "avg": [
      1.88,
      3.58,
      4.05
     ],
     "best": [
      1.95,
      3.75,
      4.2
     ],
     "books": [
      "Nya Expekt",
      "ATG",
      "CampoBet"
     ],
     "pick": null,
     "value": -0.0012,
     "margin": 0.0575,
     "book_sum": 1.0176,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.511,
       0.489
      ],
      "avg": [
       1.85,
       1.93
      ],
      "best": [
       1.89,
       2.0
      ],
      "books": [
       "Betsson",
       "ATG"
      ],
      "pick": null,
      "value": -0.0219,
      "stake": 0.0,
      "check": false,
      "n_books": 17,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "F1_20270103_Paris FC_Le Havre",
     "date": "2027-01-03",
     "time": "17:15",
     "home": "Paris FC",
     "away": "Le Havre",
     "fair": [
      0.7335,
      0.1659,
      0.1006
     ],
     "elo": [
      0.6356,
      0.223,
      0.1414
     ],
     "avg": [
      1.33,
      5.31,
      8.46
     ],
     "best": [
      1.36,
      5.6,
      9.5
     ],
     "books": [
      "Nya Expekt",
      "Unibet",
      "Unibet"
     ],
     "pick": null,
     "value": -0.0025,
     "margin": 0.0561,
     "book_sum": 1.0191,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    }
   ],
   "odds_at": "2027-01-01 18:30",
   "track": {
    "n": 0,
    "clv": null,
    "roi": null
   }
  },
  {
   "code": "P1",
   "name": "Primeira Liga",
   "matches": [
    {
     "id": "P1_20270102_Sp Lisbon_Santa Clara",
     "date": "2027-01-02",
     "time": "21:30",
     "home": "Sp Lisbon",
     "away": "Santa Clara",
     "fair": [
      0.7348,
      0.1681,
      0.0971
     ],
     "elo": [
      0.7394,
      0.1849,
      0.0757
     ],
     "avg": [
      1.32,
      4.94,
      8.08
     ],
     "best": [
      1.35,
      5.25,
      9.0
     ],
     "books": [
      "Nya Expekt",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.008,
     "margin": 0.0848,
     "book_sum": 1.0423,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5883,
       0.4117
      ],
      "avg": [
       1.6,
       2.19
      ],
      "best": [
       1.62,
       2.23
      ],
      "books": [
       "Betsson",
       "ATG"
      ],
      "pick": null,
      "value": -0.047,
      "stake": 0.0,
      "check": false,
      "n_books": 12,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "P1_20270103_Guimaraes_Rio Ave",
     "date": "2027-01-03",
     "time": "21:30",
     "home": "Guimaraes",
     "away": "Rio Ave",
     "fair": [
      0.6351,
      0.2104,
      0.1544
     ],
     "elo": [
      0.5473,
      0.2572,
      0.1955
     ],
     "avg": [
      1.51,
      4.11,
      5.44
     ],
     "best": [
      1.53,
      4.35,
      6.25
     ],
     "books": [
      "Hajper",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0282,
     "margin": 0.09,
     "book_sum": 1.0435,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5636,
       0.4364
      ],
      "avg": [
       1.66,
       2.08
      ],
      "best": [
       1.68,
       2.12
      ],
      "books": [
       "Nordic Bet",
       "Nordic Bet"
      ],
      "pick": null,
      "value": -0.0532,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "P1_20270103_Moreirense_Academico Viseu",
     "date": "2027-01-03",
     "time": "16:30",
     "home": "Moreirense",
     "away": "Academico Viseu",
     "fair": [
      0.3672,
      0.2895,
      0.3433
     ],
     "elo": [
      0.4234,
      0.2798,
      0.2968
     ],
     "avg": [
      2.52,
      3.14,
      2.68
     ],
     "best": [
      2.63,
      3.25,
      2.8
     ],
     "books": [
      "ATG",
      "ATG",
      "888sport"
     ],
     "pick": null,
     "value": -0.0342,
     "margin": 0.0875,
     "book_sum": 1.0451,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.4611,
       0.5389
      ],
      "avg": [
       1.99,
       1.73
      ],
      "best": [
       2.02,
       1.77
      ],
      "books": [
       "Nordic Bet",
       "Nya Expekt"
      ],
      "pick": null,
      "value": -0.0462,
      "stake": 0.0,
      "check": false,
      "n_books": 14,
      "fetched": "2027-01-01 18:30"
     }
    },
    {
     "id": "P1_20270104_Estoril_Maritimo",
     "date": "2027-01-04",
     "time": "21:15",
     "home": "Estoril",
     "away": "Maritimo",
     "fair": [
      0.4671,
      0.271,
      0.2619
     ],
     "elo": [
      0.529,
      0.2618,
      0.2093
     ],
     "avg": [
      2.01,
      3.32,
      3.42
     ],
     "best": [
      2.08,
      3.4,
      3.55
     ],
     "books": [
      "Nordic Bet",
      "CampoBet",
      "Nordic Bet"
     ],
     "pick": null,
     "value": -0.0285,
     "margin": 0.0907,
     "book_sum": 1.0566,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.495,
       0.505
      ],
      "avg": [
       1.87,
       1.83
      ],
      "best": [
       1.97,
       1.88
      ],
      "books": [
       "ATG",
       "Nordic Bet"
      ],
      "pick": null,
      "value": -0.0249,
      "stake": 0.0,
      "check": false,
      "n_books": 15,
      "fetched": "2027-01-01 18:30"
     }
    }
   ],
   "odds_at": "2026-12-30 18:04",
   "track": {
    "n": 0,
    "clv": null,
    "roi": null
   }
  },
  {
   "code": "N1",
   "name": "Eredivisie",
   "matches": [],
   "odds_at": "2026-12-20 16:17",
   "track": {
    "n": 3,
    "clv": 0.09663410240379977,
    "roi": -0.6266666666666666
   }
  },
  {
   "code": "B1",
   "name": "Pro League",
   "matches": [],
   "odds_at": "2026-12-27 17:17",
   "track": {
    "n": 6,
    "clv": 0.06781228093125069,
    "roi": -0.3
   }
  },
  {
   "code": "T1",
   "name": "Süper Lig",
   "matches": [],
   "odds_at": "2026-12-20 16:17",
   "track": {
    "n": 0,
    "clv": null,
    "roi": null
   }
  }
 ],
 "problems": [],
 "history": [
  {
   "date": "2026-12-30",
   "league": "E0",
   "home": "Ipswich",
   "away": "Chelsea",
   "pick": "H",
   "odds": 5.5,
   "result": "0–4",
   "clv": 0.028,
   "profit": -1.0
  },
  {
   "date": "2026-12-30",
   "league": "E0",
   "home": "Fulham",
   "away": "Arsenal",
   "pick": "D",
   "odds": 4.6,
   "result": "1–2",
   "clv": 0.0315,
   "profit": -1.0
  },
  {
   "date": "2026-12-30",
   "league": "E0",
   "home": "Crystal Palace",
   "away": "Bournemouth",
   "pick": "H",
   "odds": 3.9,
   "result": "0–2",
   "clv": 0.083,
   "profit": -1.0
  },
  {
   "date": "2026-12-29",
   "league": "E1",
   "home": "West Brom",
   "away": "Preston",
   "pick": "H",
   "odds": 1.5,
   "result": "0–6",
   "clv": -0.0168,
   "profit": -1.0
  },
  {
   "date": "2026-12-29",
   "league": "E1",
   "home": "Watford",
   "away": "Wolves",
   "pick": "H",
   "odds": 6.4,
   "result": "0–0",
   "clv": 0.301,
   "profit": -1.0
  },
  {
   "date": "2026-12-29",
   "league": "E1",
   "home": "Southampton",
   "away": "West Ham",
   "pick": "H",
   "odds": 2.7,
   "result": "0–3",
   "clv": 0.0378,
   "profit": -1.0
  },
  {
   "date": "2026-12-29",
   "league": "E1",
   "home": "Norwich",
   "away": "Charlton",
   "pick": "H",
   "odds": 1.55,
   "result": "1–0",
   "clv": -0.0174,
   "profit": 0.55
  },
  {
   "date": "2026-12-29",
   "league": "E1",
   "home": "Middlesbrough",
   "away": "Bolton",
   "pick": "H",
   "odds": 1.3,
   "result": "3–2",
   "clv": -0.0539,
   "profit": 0.3
  },
  {
   "date": "2026-12-29",
   "league": "E0",
   "home": "Tottenham",
   "away": "Brighton",
   "pick": "H",
   "odds": 3.35,
   "result": "1–1",
   "clv": -0.0007,
   "profit": -1.0
  },
  {
   "date": "2026-12-27",
   "league": "B1",
   "home": "Anderlecht",
   "away": "St Truiden",
   "pick": "A",
   "odds": 4.3,
   "result": "2–2",
   "clv": 0.124,
   "profit": -1.0
  },
  {
   "date": "2026-12-27",
   "league": "B1",
   "home": "Genk",
   "away": "Lommel SK",
   "pick": "H",
   "odds": 1.36,
   "result": "0–1",
   "clv": 0.0166,
   "profit": -1.0
  },
  {
   "date": "2026-12-27",
   "league": "E0",
   "home": "Crystal Palace",
   "away": "Arsenal",
   "pick": "H",
   "odds": 8.5,
   "result": "1–1",
   "clv": 0.0521,
   "profit": -1.0
  },
  {
   "date": "2026-12-26",
   "league": "E0",
   "home": "Everton",
   "away": "Sunderland",
   "pick": "A",
   "odds": 4.8,
   "result": "0–2",
   "clv": -0.0659,
   "profit": 3.8
  },
  {
   "date": "2026-12-26",
   "league": "E0",
   "home": "Hull",
   "away": "Liverpool",
   "pick": "A",
   "odds": 1.64,
   "result": "1–1",
   "clv": 0.0049,
   "profit": -1.0
  },
  {
   "date": "2026-12-26",
   "league": "B1",
   "home": "RAAL La Louviere",
   "away": "Beveren",
   "pick": "A",
   "odds": 2.75,
   "result": "0–1",
   "clv": 0.1153,
   "profit": 1.75
  },
  {
   "date": "2026-12-26",
   "league": "E1",
   "home": "Bolton",
   "away": "Burnley",
   "pick": "H",
   "odds": 2.38,
   "result": "2–1",
   "clv": 0.0194,
   "profit": 1.38
  },
  {
   "date": "2026-12-21",
   "league": "E0",
   "home": "Chelsea",
   "away": "Aston Villa",
   "pick": "A",
   "odds": 3.65,
   "result": "0–2",
   "clv": -0.0019,
   "profit": 2.65
  },
  {
   "date": "2026-12-20",
   "league": "B1",
   "home": "St Truiden",
   "away": "Kortrijk",
   "pick": "H",
   "odds": 1.45,
   "result": "5–1",
   "clv": 0.0327,
   "profit": 0.45
  },
  {
   "date": "2026-12-20",
   "league": "N1",
   "home": "PSV Eindhoven",
   "away": "Zwolle",
   "pick": "H",
   "odds": 1.12,
   "result": "1–0",
   "clv": 0.0126,
   "profit": 0.12
  },
  {
   "date": "2026-12-20",
   "league": "N1",
   "home": "Feyenoord",
   "away": "Twente",
   "pick": "H",
   "odds": 2.28,
   "result": "1–4",
   "clv": 0.1259,
   "profit": -1.0
  },
  {
   "date": "2026-12-20",
   "league": "E0",
   "home": "Arsenal",
   "away": "Man United",
   "pick": "A",
   "odds": 8.5,
   "result": "3–2",
   "clv": 0.1223,
   "profit": -1.0
  },
  {
   "date": "2026-12-19",
   "league": "B1",
   "home": "Cercle Brugge",
   "away": "Waregem",
   "pick": "A",
   "odds": 2.7,
   "result": "3–3",
   "clv": 0.0077,
   "profit": -1.0
  },
  {
   "date": "2026-12-19",
   "league": "N1",
   "home": "Excelsior",
   "away": "AZ Alkmaar",
   "pick": "H",
   "odds": 4.5,
   "result": "1–3",
   "clv": 0.1515,
   "profit": -1.0
  },
  {
   "date": "2026-12-19",
   "league": "D1",
   "home": "Leverkusen",
   "away": "Ein Frankfurt",
   "pick": "H",
   "odds": 1.53,
   "result": "4–1",
   "clv": 0.0638,
   "profit": 0.53
  },
  {
   "date": "2026-12-19",
   "league": "D1",
   "home": "Augsburg",
   "away": "Paderborn",
   "pick": "H",
   "odds": 1.7,
   "result": "3–2",
   "clv": 0.1006,
   "profit": 0.7
  },
  {
   "date": "2026-12-19",
   "league": "E1",
   "home": "Southampton",
   "away": "Blackburn",
   "pick": "A",
   "odds": 5.6,
   "result": "3–2",
   "clv": -0.1401,
   "profit": -1.0
  },
  {
   "date": "2026-12-18",
   "league": "B1",
   "home": "Antwerp",
   "away": "Oud-Heverlee Leuven",
   "pick": "A",
   "odds": 3.0,
   "result": "1–0",
   "clv": 0.1107,
   "profit": -1.0
  },
  {
   "date": "2026-12-18",
   "league": "E1",
   "home": "West Brom",
   "away": "Sheffield United",
   "pick": "A",
   "odds": 4.0,
   "result": "2–0",
   "clv": -0.0288,
   "profit": -1.0
  }
 ],
 "totals": {
  "track": {
   "n": 0,
   "clv": null,
   "roi": null
  },
  "calibration": [
   {
    "bucket": "under 0 %",
    "n": 103,
    "clv": -0.02680350695265273,
    "se": 0.006396422347242497
   },
   {
    "bucket": "0–1 %",
    "n": 0,
    "clv": null,
    "se": null
   },
   {
    "bucket": "1–2 %",
    "n": 0,
    "clv": null,
    "se": null
   },
   {
    "bucket": "minst 2 %",
    "n": 0,
    "clv": null,
    "se": null
   }
  ],
  "pending": 0,
  "backtest": {
   "seasons": "2019/20–2026/27",
   "matches": 26546,
   "thresholds": [
    {
     "threshold": 0.0,
     "n": 5163,
     "clv": 0.014179213682049852,
     "se": 0.0008629388427252912,
     "pos": 0.6168894053844663,
     "roi": 0.014815030021305438,
     "roi_se": 0.012592205155969139
    },
    {
     "threshold": 0.01,
     "n": 1491,
     "clv": 0.03279448851206261,
     "se": 0.0018954829741980755,
     "pos": 0.7176391683433937,
     "roi": 0.055392354124748494,
     "roi_se": 0.02418709050979658
    },
    {
     "threshold": 0.02,
     "n": 467,
     "clv": 0.059686548924718134,
     "se": 0.004301425300949678,
     "pos": 0.8029978586723768,
     "roi": 0.07124197002141326,
     "roi_se": 0.04511337356816746
    }
   ],
   "buckets": [
    {
     "bucket": "under 0 %",
     "n": 21364,
     "clv": -0.012396775497562029,
     "se": 0.0003591818114099119,
     "pos": 0.3968357985395993,
     "roi": -0.023599045122636213,
     "roi_se": 0.006004569846226129
    },
    {
     "bucket": "0–1 %",
     "n": 3691,
     "clv": 0.00659467857637486,
     "se": 0.0009068812523800402,
     "pos": 0.5757247358439447,
     "roi": -0.0008398807911135284,
     "roi_se": 0.014696839930653039
    },
    {
     "bucket": "1–2 %",
     "n": 1024,
     "clv": 0.020530238304337867,
     "se": 0.0018183455183794447,
     "pos": 0.6787109375,
     "roi": 0.04816406249999999,
     "roi_se": 0.028595492208205075
    },
    {
     "bucket": "minst 2 %",
     "n": 467,
     "clv": 0.059686548924718134,
     "se": 0.004301425300949678,
     "pos": 0.8029978586723768,
     "roi": 0.07124197002141326,
     "roi_se": 0.04511337356816746
    }
   ],
   "by_season": [
    {
     "name": "1920",
     "n": 269,
     "clv": 0.03303085924540781,
     "se": 0.004525077296631433,
     "pos": 0.7472118959107806,
     "roi": 0.04308550185873606,
     "roi_se": 0.057518833237612484
    },
    {
     "name": "2021",
     "n": 380,
     "clv": 0.02778164923431727,
     "se": 0.0032952137190520505,
     "pos": 0.7105263157894737,
     "roi": 0.05923684210526315,
     "roi_se": 0.047496649008324066
    },
    {
     "name": "2122",
     "n": 367,
     "clv": 0.031004891087667276,
     "se": 0.0036141451231583056,
     "pos": 0.7247956403269755,
     "roi": 0.10730245231607628,
     "roi_se": 0.04751579734220198
    },
    {
     "name": "2223",
     "n": 228,
     "clv": 0.026186295614675448,
     "se": 0.0035610389911387755,
     "pos": 0.6798245614035088,
     "roi": -0.006710526315789489,
     "roi_se": 0.062461957336914016
    },
    {
     "name": "2324",
     "n": 112,
     "clv": 0.028966024652914497,
     "se": 0.006060274900073235,
     "pos": 0.7232142857142857,
     "roi": 0.12026785714285713,
     "roi_se": 0.08772218158800187
    },
    {
     "name": "2425",
     "n": 89,
     "clv": 0.030591883617529264,
     "se": 0.008653076807595354,
     "pos": 0.6741573033707865,
     "roi": 0.05348314606741573,
     "roi_se": 0.1017640751689149
    },
    {
     "name": "2526",
     "n": 20,
     "clv": 0.046902881872229955,
     "se": 0.01783419128117512,
     "pos": 0.7,
     "roi": -0.258,
     "roi_se": 0.18953211087473162
    },
    {
     "name": "2627",
     "n": 26,
     "clv": 0.20000207906073314,
     "se": 0.030721022980015972,
     "pos": 0.8846153846153846,
     "roi": -0.09346153846153848,
     "roi_se": 0.23439542021496812
    }
   ],
   "by_side": [
    {
     "name": "över",
     "n": 800,
     "clv": 0.03174082441526431,
     "se": 0.0025879422285097734,
     "pos": 0.695,
     "roi": 0.0680875,
     "roi_se": 0.031323850756451596
    },
    {
     "name": "under",
     "n": 691,
     "clv": 0.03401436011472343,
     "se": 0.0027853157249250315,
     "pos": 0.743849493487699,
     "roi": 0.04069464544138929,
     "roi_se": 0.037548278913639044
    }
   ],
   "by_league": [
    {
     "name": "E0",
     "n": 194,
     "clv": 0.055190336523074014,
     "se": 0.00810061005547884,
     "pos": 0.6752577319587629,
     "roi": 0.031958762886597936,
     "roi_se": 0.06876757695100337
    },
    {
     "name": "E1",
     "n": 144,
     "clv": 0.037020394556275336,
     "se": 0.004322560445992577,
     "pos": 0.8472222222222222,
     "roi": 0.15826388888888887,
     "roi_se": 0.08012775891807902
    },
    {
     "name": "SP1",
     "n": 200,
     "clv": 0.024245101264267904,
     "se": 0.004832467562073967,
     "pos": 0.68,
     "roi": -0.0538,
     "roi_se": 0.062626096315342
    },
    {
     "name": "I1",
     "n": 165,
     "clv": 0.025428981223922165,
     "se": 0.0048063264188972785,
     "pos": 0.6848484848484848,
     "roi": 0.07963636363636364,
     "roi_se": 0.0712192875889612
    },
    {
     "name": "D1",
     "n": 120,
     "clv": 0.02000583714611711,
     "se": 0.004496132002446428,
     "pos": 0.6833333333333333,
     "roi": 0.1265,
     "roi_se": 0.0739600779965442
    },
    {
     "name": "F1",
     "n": 135,
     "clv": 0.030228590789239666,
     "se": 0.004936892156058887,
     "pos": 0.7037037037037037,
     "roi": 0.076,
     "roi_se": 0.07730831069983014
    },
    {
     "name": "P1",
     "n": 140,
     "clv": 0.021061972354860695,
     "se": 0.005977909806882858,
     "pos": 0.6857142857142857,
     "roi": -0.011714285714285724,
     "roi_se": 0.08191044559898
    },
    {
     "name": "N1",
     "n": 131,
     "clv": 0.0322950680252574,
     "se": 0.004592995755031917,
     "pos": 0.7480916030534351,
     "roi": 0.06458015267175572,
     "roi_se": 0.08374045266249525
    },
    {
     "name": "B1",
     "n": 129,
     "clv": 0.03356197044878676,
     "se": 0.006410610003383965,
     "pos": 0.751937984496124,
     "roi": 0.08984496124031008,
     "roi_se": 0.08946451813992659
    },
    {
     "name": "T1",
     "n": 133,
     "clv": 0.04378596745970287,
     "se": 0.007330453226800583,
     "pos": 0.7518796992481203,
     "roi": 0.055413533834586456,
     "roi_se": 0.08373531512627104
    }
   ],
   "calibration_market": [
    {
     "p": "0%–40%",
     "n": 1790,
     "predicted": 0.363283598934435,
     "actual": 0.376536312849162
    },
    {
     "p": "40%–45%",
     "n": 3733,
     "predicted": 0.42346534522753804,
     "actual": 0.41735869274042325
    },
    {
     "p": "45%–50%",
     "n": 4964,
     "predicted": 0.47273338724269415,
     "actual": 0.4728041901692184
    },
    {
     "p": "50%–55%",
     "n": 5440,
     "predicted": 0.5231456077018697,
     "actual": 0.5191176470588236
    },
    {
     "p": "55%–60%",
     "n": 4752,
     "predicted": 0.5740304243816489,
     "actual": 0.57996632996633
    },
    {
     "p": "60%–100%",
     "n": 5867,
     "predicted": 0.6642066499035466,
     "actual": 0.6628600647690472
    }
   ],
   "stress": [
    {
     "name": "utan värde ≥10 %",
     "n": 1457,
     "clv": 0.027069231100163304,
     "se": 0.001584583911718882,
     "pos": 0.7110501029512697,
     "roi": 0.051283459162663005,
     "roi_se": 0.024240356649446366
    },
    {
     "name": "oddsen −2 %",
     "n": 204,
     "clv": 0.07127429570179218,
     "se": 0.00789842260733116,
     "pos": 0.8088235294117647,
     "roi": 0.09332450980392155,
     "roi_se": 0.07049670307426466
    },
    {
     "name": "bara Bet365",
     "n": 10,
     "clv": 0.04567215819255589,
     "se": 0.02504200743279344,
     "pos": 0.6,
     "roi": 0.42699999999999994,
     "roi_se": 0.24561057704332595
    }
   ],
   "model": {
    "n": 19479,
    "market": 0.672154876917981,
    "poisson": 0.6869886761558156,
    "both": 0.6721455220719182,
    "diff": -9.354846062821257e-06,
    "diff_se": 0.00017010798941068434
   }
  },
  "history": []
 }
};
