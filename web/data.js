window.ODDS = {
 "updated": "2026-12-22 22:31",
 "value_threshold": 0.01,
 "strong_threshold": 0.02,
 "check_threshold": 0.1,
 "kelly_fraction": 0.25,
 "kelly_cap": 0.02,
 "track": {
  "n": 12,
  "clv": 0.04640183985051211,
  "roi": -0.2125
 },
 "calibration": [
  {
   "bucket": "under 0 %",
   "n": 57,
   "clv": -0.024751631113415277,
   "se": 0.01047357468475528
  },
  {
   "bucket": "0–1 %",
   "n": 16,
   "clv": 0.010596083199357738,
   "se": 0.017317374099985947
  },
  {
   "bucket": "1–2 %",
   "n": 10,
   "clv": 0.057461388643800036,
   "se": 0.019527147746980316
  },
  {
   "bucket": "minst 2 %",
   "n": 2,
   "clv": -0.0088959041159275,
   "se": 0.13115787917295813
  }
 ],
 "accuracy": {
  "n": 85,
  "market": 0.9436878587703666,
  "elo": 0.9718346392935132
 },
 "pending": 4,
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
     "id": "E0_20261226_Aston Villa_Leeds",
     "date": "2026-12-26",
     "time": "13:30",
     "home": "Aston Villa",
     "away": "Leeds",
     "fair": [
      0.4192,
      0.2726,
      0.3082
     ],
     "elo": [
      0.4833,
      0.2567,
      0.26
     ],
     "avg": [
      2.28,
      3.43,
      3.05
     ],
     "best": [
      2.32,
      3.6,
      3.25
     ],
     "books": [
      "Hajper",
      "Nya Expekt",
      "Nya Expekt"
     ],
     "pick": null,
     "value": 0.0016,
     "margin": 0.058,
     "book_sum": 1.0165,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5101,
       0.4899
      ],
      "avg": [
       1.85,
       1.92
      ],
      "best": [
       1.89,
       1.94
      ],
      "books": [
       "Betsson",
       "Betsson"
      ],
      "pick": null,
      "value": -0.0359,
      "stake": 0.0,
      "check": false,
      "n_books": 13,
      "fetched": "2026-12-18 14:40"
     }
    },
    {
     "id": "E0_20261226_Everton_Sunderland",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Everton",
     "away": "Sunderland",
     "fair": [
      0.5259,
      0.2679,
      0.2063
     ],
     "elo": [
      0.5024,
      0.2535,
      0.2441
     ],
     "avg": [
      1.84,
      3.47,
      4.45
     ],
     "best": [
      1.87,
      3.65,
      4.7
     ],
     "books": [
      "ATG",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0166,
     "margin": 0.0574,
     "book_sum": 1.0215,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261226_Fulham_Brighton",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Fulham",
     "away": "Brighton",
     "fair": [
      0.238,
      0.2534,
      0.5086
     ],
     "elo": [
      0.2671,
      0.2586,
      0.4743
     ],
     "avg": [
      3.88,
      3.66,
      1.9
     ],
     "best": [
      4.03,
      3.9,
      1.94
     ],
     "books": [
      "Betsson",
      "Nya Expekt",
      "Nya Expekt"
     ],
     "pick": null,
     "value": -0.0117,
     "margin": 0.0583,
     "book_sum": 1.02,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261226_Hull_Liverpool",
     "date": "2026-12-26",
     "time": "18:30",
     "home": "Hull",
     "away": "Liverpool",
     "fair": [
      0.1564,
      0.2039,
      0.6397
     ],
     "elo": [
      0.2766,
      0.26,
      0.4634
     ],
     "avg": [
      5.71,
      4.45,
      1.52
     ],
     "best": [
      6.1,
      4.75,
      1.56
     ],
     "books": [
      "Nordic Bet",
      "CampoBet",
      "ATG"
     ],
     "pick": null,
     "value": -0.002,
     "margin": 0.0574,
     "book_sum": 1.0155,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261226_Ipswich_Brentford",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Ipswich",
     "away": "Brentford",
     "fair": [
      0.2101,
      0.2277,
      0.5622
     ],
     "elo": [
      0.1524,
      0.2244,
      0.6233
     ],
     "avg": [
      4.36,
      4.04,
      1.72
     ],
     "best": [
      4.6,
      4.2,
      1.78
     ],
     "books": [
      "Nordic Bet",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": 0.0008,
     "margin": 0.0575,
     "book_sum": 1.0173,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261226_Newcastle_Man City",
     "date": "2026-12-26",
     "time": "21:00",
     "home": "Newcastle",
     "away": "Man City",
     "fair": [
      0.2428,
      0.2285,
      0.5286
     ],
     "elo": [
      0.2697,
      0.259,
      0.4713
     ],
     "avg": [
      3.8,
      4.03,
      1.82
     ],
     "best": [
      4.0,
      4.3,
      1.85
     ],
     "books": [
      "ATG",
      "ATG",
      "Mr Green"
     ],
     "pick": null,
     "value": -0.0173,
     "margin": 0.0592,
     "book_sum": 1.0231,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261226_Tottenham_Bournemouth",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Tottenham",
     "away": "Bournemouth",
     "fair": [
      0.4399,
      0.2622,
      0.2979
     ],
     "elo": [
      0.3294,
      0.2652,
      0.4053
     ],
     "avg": [
      2.18,
      3.55,
      3.15
     ],
     "best": [
      2.2,
      3.8,
      3.3
     ],
     "books": [
      "888sport",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0036,
     "margin": 0.0588,
     "book_sum": 1.0207,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261227_Coventry_Chelsea",
     "date": "2026-12-27",
     "time": "15:00",
     "home": "Coventry",
     "away": "Chelsea",
     "fair": [
      0.1974,
      0.2124,
      0.5902
     ],
     "elo": [
      0.2818,
      0.2608,
      0.4574
     ],
     "avg": [
      4.6,
      4.29,
      1.64
     ],
     "best": [
      4.85,
      4.5,
      1.68
     ],
     "books": [
      "Nordic Bet",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0085,
     "margin": 0.0594,
     "book_sum": 1.0236,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261227_Crystal Palace_Arsenal",
     "date": "2026-12-27",
     "time": "20:00",
     "home": "Crystal Palace",
     "away": "Arsenal",
     "fair": [
      0.1307,
      0.1909,
      0.6784
     ],
     "elo": [
      0.1099,
      0.2006,
      0.6895
     ],
     "avg": [
      6.67,
      4.68,
      1.44
     ],
     "best": [
      7.5,
      4.9,
      1.45
     ],
     "books": [
      "ATG",
      "ATG",
      "Hajper"
     ],
     "pick": null,
     "value": -0.0164,
     "margin": 0.0599,
     "book_sum": 1.0271,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E0_20261227_Man United_Nott'm Forest",
     "date": "2026-12-27",
     "time": "17:30",
     "home": "Man United",
     "away": "Nott'm Forest",
     "fair": [
      0.4538,
      0.2545,
      0.2917
     ],
     "elo": [
      0.4161,
      0.2643,
      0.3196
     ],
     "avg": [
      2.11,
      3.64,
      3.2
     ],
     "best": [
      2.15,
      3.8,
      3.4
     ],
     "books": [
      "Mr Green",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0083,
     "margin": 0.0605,
     "book_sum": 1.0224,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    }
   ],
   "odds_at": "2026-12-21 20:04",
   "track": {
    "n": 2,
    "clv": 0.06017138566417923,
    "roi": 0.825
   }
  },
  {
   "code": "E1",
   "name": "Championship",
   "matches": [
    {
     "id": "E1_20261226_Blackburn_Birmingham",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Blackburn",
     "away": "Birmingham",
     "fair": [
      0.2728,
      0.2641,
      0.4631
     ],
     "elo": [
      0.3686,
      0.2774,
      0.354
     ],
     "avg": [
      3.33,
      3.44,
      2.04
     ],
     "best": [
      3.45,
      3.55,
      2.18
     ],
     "books": [
      "Nordic Bet",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": 0.0096,
     "margin": 0.081,
     "book_sum": 1.0303,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Bolton_Burnley",
     "date": "2026-12-26",
     "time": "13:30",
     "home": "Bolton",
     "away": "Burnley",
     "fair": [
      0.4247,
      0.2564,
      0.3189
     ],
     "elo": [
      0.2973,
      0.2737,
      0.4289
     ],
     "avg": [
      2.22,
      3.55,
      2.9
     ],
     "best": [
      2.38,
      3.67,
      3.0
     ],
     "books": [
      "LeoVegas",
      "Betinia",
      "Betinia"
     ],
     "pick": "H",
     "value": 0.0107,
     "margin": 0.0783,
     "book_sum": 1.026,
     "arb": false,
     "check": false,
     "stake": 0.0019,
     "ou": null
    },
    {
     "id": "E1_20261226_Cardiff_Millwall",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Cardiff",
     "away": "Millwall",
     "fair": [
      0.4688,
      0.2358,
      0.2955
     ],
     "elo": [
      0.3973,
      0.2766,
      0.3261
     ],
     "avg": [
      2.02,
      3.81,
      3.1
     ],
     "best": [
      2.08,
      4.0,
      3.3
     ],
     "books": [
      "Svenska Spel",
      "Betinia",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.025,
     "margin": 0.0808,
     "book_sum": 1.0338,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Charlton_Southampton",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Charlton",
     "away": "Southampton",
     "fair": [
      0.2467,
      0.2495,
      0.5039
     ],
     "elo": [
      0.2484,
      0.2659,
      0.4857
     ],
     "avg": [
      3.67,
      3.63,
      1.89
     ],
     "best": [
      3.95,
      3.8,
      1.96
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Nordic Bet"
     ],
     "pick": null,
     "value": -0.0124,
     "margin": 0.0779,
     "book_sum": 1.0265,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Lincoln_West Brom",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Lincoln",
     "away": "West Brom",
     "fair": [
      0.2384,
      0.2726,
      0.4891
     ],
     "elo": [
      0.2624,
      0.2686,
      0.469
     ],
     "avg": [
      3.79,
      3.35,
      1.94
     ],
     "best": [
      4.0,
      3.5,
      2.02
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0121,
     "margin": 0.077,
     "book_sum": 1.0308,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Portsmouth_Watford",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Portsmouth",
     "away": "Watford",
     "fair": [
      0.492,
      0.269,
      0.239
     ],
     "elo": [
      0.5254,
      0.2593,
      0.2153
     ],
     "avg": [
      1.93,
      3.38,
      3.78
     ],
     "best": [
      2.0,
      3.55,
      4.0
     ],
     "books": [
      "Mr Green",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0159,
     "margin": 0.0777,
     "book_sum": 1.0317,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Preston_Derby",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Preston",
     "away": "Derby",
     "fair": [
      0.3907,
      0.2799,
      0.3294
     ],
     "elo": [
      0.3878,
      0.277,
      0.3351
     ],
     "avg": [
      2.41,
      3.29,
      2.83
     ],
     "best": [
      2.48,
      3.45,
      2.95
     ],
     "books": [
      "ATG",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0283,
     "margin": 0.0732,
     "book_sum": 1.0321,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_QPR_Bristol City",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "QPR",
     "away": "Bristol City",
     "fair": [
      0.5845,
      0.2277,
      0.1877
     ],
     "elo": [
      0.5517,
      0.2532,
      0.1952
     ],
     "avg": [
      1.64,
      3.91,
      4.67
     ],
     "best": [
      1.68,
      4.1,
      5.0
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.018,
     "margin": 0.0797,
     "book_sum": 1.0391,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Sheffield United_Middlesbrough",
     "date": "2026-12-26",
     "time": "13:30",
     "home": "Sheffield United",
     "away": "Middlesbrough",
     "fair": [
      0.2902,
      0.2622,
      0.4476
     ],
     "elo": [
      0.3379,
      0.2769,
      0.3853
     ],
     "avg": [
      3.16,
      3.47,
      2.11
     ],
     "best": [
      3.35,
      3.7,
      2.17
     ],
     "books": [
      "ATG",
      "ATG",
      "CampoBet"
     ],
     "pick": null,
     "value": -0.0279,
     "margin": 0.0785,
     "book_sum": 1.0296,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Stoke_Wrexham",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Stoke",
     "away": "Wrexham",
     "fair": [
      0.4326,
      0.3031,
      0.2643
     ],
     "elo": [
      0.4111,
      0.2758,
      0.3131
     ],
     "avg": [
      2.18,
      3.04,
      3.45
     ],
     "best": [
      2.28,
      3.25,
      3.67
     ],
     "books": [
      "ATG",
      "ATG",
      "CampoBet"
     ],
     "pick": null,
     "value": -0.0136,
     "margin": 0.077,
     "book_sum": 1.0188,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_West Ham_Norwich",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "West Ham",
     "away": "Norwich",
     "fair": [
      0.5686,
      0.2267,
      0.2047
     ],
     "elo": [
      0.3802,
      0.2772,
      0.3425
     ],
     "avg": [
      1.69,
      3.94,
      4.33
     ],
     "best": [
      1.73,
      4.25,
      4.6
     ],
     "books": [
      "Mr Green",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0163,
     "margin": 0.078,
     "book_sum": 1.0307,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "E1_20261226_Wolves_Swansea",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Wolves",
     "away": "Swansea",
     "fair": [
      0.6441,
      0.2072,
      0.1486
     ],
     "elo": [
      0.524,
      0.2596,
      0.2164
     ],
     "avg": [
      1.5,
      4.24,
      5.75
     ],
     "best": [
      1.54,
      4.5,
      6.33
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Betinia"
     ],
     "pick": null,
     "value": -0.0081,
     "margin": 0.0781,
     "book_sum": 1.0296,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    }
   ],
   "odds_at": "2026-12-21 20:04",
   "track": {
    "n": 2,
    "clv": -0.08441479416917058,
    "roi": -1.0
   }
  },
  {
   "code": "SP1",
   "name": "La Liga",
   "matches": [],
   "odds_at": "2026-12-21 20:04",
   "track": {
    "n": 0,
    "clv": null,
    "roi": null
   }
  },
  {
   "code": "I1",
   "name": "Serie A",
   "matches": [],
   "odds_at": "2026-12-20 16:17",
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
   "matches": [],
   "odds_at": null,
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
     "id": "P1_20261222_Sp Braga_Academico Viseu",
     "date": "2026-12-22",
     "time": "19:45",
     "home": "Sp Braga",
     "away": "Academico Viseu",
     "fair": [
      0.6832,
      0.1891,
      0.1277
     ],
     "elo": [
      0.6371,
      0.2289,
      0.134
     ],
     "avg": [
      1.41,
      4.53,
      6.47
     ],
     "best": [
      1.44,
      4.9,
      7.0
     ],
     "books": [
      "Mr Green",
      "Hajper",
      "ATG"
     ],
     "pick": null,
     "value": -0.0162,
     "margin": 0.0828,
     "book_sum": 1.0414,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": {
      "fair": [
       0.5692,
       0.4308
      ],
      "avg": [
       1.65,
       2.11
      ],
      "best": [
       1.68,
       2.17
      ],
      "books": [
       "Nordic Bet",
       "ATG"
      ],
      "pick": null,
      "value": -0.0437,
      "stake": 0.0,
      "check": false,
      "n_books": 11,
      "fetched": "2026-12-18 14:40"
     }
    },
    {
     "id": "P1_20261222_Sp Lisbon_Estoril",
     "date": "2026-12-22",
     "time": "21:45",
     "home": "Sp Lisbon",
     "away": "Estoril",
     "fair": [
      0.8417,
      0.1036,
      0.0547
     ],
     "elo": [
      0.8517,
      0.1203,
      0.028
     ],
     "avg": [
      1.16,
      7.29,
      12.77
     ],
     "best": [
      1.18,
      7.5,
      16.0
     ],
     "books": [
      "CampoBet",
      "888sport",
      "ATG"
     ],
     "pick": null,
     "value": -0.0068,
     "margin": 0.0753,
     "book_sum": 1.0433,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "P1_20261227_Santa Clara_Estrela",
     "date": "2026-12-27",
     "time": "16:30",
     "home": "Santa Clara",
     "away": "Estrela",
     "fair": [
      0.4847,
      0.2714,
      0.2439
     ],
     "elo": [
      0.6165,
      0.2362,
      0.1473
     ],
     "avg": [
      1.94,
      3.3,
      3.64
     ],
     "best": [
      2.0,
      3.4,
      3.85
     ],
     "books": [
      "888sport",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0305,
     "margin": 0.0927,
     "book_sum": 1.0539,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "P1_20261228_Gil Vicente_Arouca",
     "date": "2026-12-28",
     "time": "19:45",
     "home": "Gil Vicente",
     "away": "Arouca",
     "fair": [
      0.4689,
      0.2755,
      0.2555
     ],
     "elo": [
      0.4519,
      0.2759,
      0.2722
     ],
     "avg": [
      2.0,
      3.24,
      3.47
     ],
     "best": [
      2.05,
      3.35,
      3.65
     ],
     "books": [
      "888sport",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0387,
     "margin": 0.098,
     "book_sum": 1.0603,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "P1_20261228_Maritimo_Sp Braga",
     "date": "2026-12-28",
     "time": "19:00",
     "home": "Maritimo",
     "away": "Sp Braga",
     "fair": [
      0.1437,
      0.2235,
      0.6328
     ],
     "elo": [
      0.1267,
      0.2269,
      0.6463
     ],
     "avg": [
      5.71,
      3.84,
      1.51
     ],
     "best": [
      6.33,
      4.05,
      1.57
     ],
     "books": [
      "Betinia",
      "Betsson",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0064,
     "margin": 0.0988,
     "book_sum": 1.0418,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "P1_20261228_Porto_Nacional",
     "date": "2026-12-28",
     "time": "21:45",
     "home": "Porto",
     "away": "Nacional",
     "fair": [
      0.9094,
      0.0648,
      0.0257
     ],
     "elo": [
      0.8661,
      0.1106,
      0.0233
     ],
     "avg": [
      1.08,
      9.19,
      19.43
     ],
     "best": [
      1.1,
      10.0,
      24.0
     ],
     "books": [
      "Mr Green",
      "Svenska Spel",
      "Nordic Bet"
     ],
     "pick": null,
     "value": 0.0004,
     "margin": 0.0862,
     "book_sum": 1.0508,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "P1_20261229_Casa Pia_Famalicao",
     "date": "2026-12-29",
     "time": "19:45",
     "home": "Casa Pia",
     "away": "Famalicao",
     "fair": [
      0.3284,
      0.2831,
      0.3884
     ],
     "elo": [
      0.2307,
      0.2686,
      0.5007
     ],
     "avg": [
      2.76,
      3.16,
      2.37
     ],
     "best": [
      2.8,
      3.25,
      2.45
     ],
     "books": [
      "Betinia",
      "Betinia",
      "Nordic Bet"
     ],
     "pick": null,
     "value": -0.0483,
     "margin": 0.1007,
     "book_sum": 1.073,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    }
   ],
   "odds_at": "2026-12-22 17:52",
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
   "matches": [
    {
     "id": "B1_20261226_Club Brugge_Charleroi",
     "date": "2026-12-26",
     "time": "13:30",
     "home": "Club Brugge",
     "away": "Charleroi",
     "fair": [
      0.7074,
      0.1672,
      0.1254
     ],
     "elo": [
      0.6779,
      0.2014,
      0.1207
     ],
     "avg": [
      1.37,
      5.03,
      6.53
     ],
     "best": [
      1.41,
      5.4,
      7.0
     ],
     "books": [
      "ATG",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0025,
     "margin": 0.0836,
     "book_sum": 1.0373,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "B1_20261226_Kortrijk_Cercle Brugge",
     "date": "2026-12-26",
     "time": "16:00",
     "home": "Kortrijk",
     "away": "Cercle Brugge",
     "fair": [
      0.387,
      0.2609,
      0.3521
     ],
     "elo": [
      0.3105,
      0.2649,
      0.4247
     ],
     "avg": [
      2.38,
      3.42,
      2.6
     ],
     "best": [
      2.55,
      3.6,
      2.75
     ],
     "books": [
      "ATG",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0132,
     "margin": 0.0977,
     "book_sum": 1.0336,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "B1_20261226_Oud-Heverlee Leuven_Westerlo",
     "date": "2026-12-26",
     "time": "18:15",
     "home": "Oud-Heverlee Leuven",
     "away": "Westerlo",
     "fair": [
      0.4202,
      0.2478,
      0.332
     ],
     "elo": [
      0.418,
      0.2635,
      0.3186
     ],
     "avg": [
      2.23,
      3.64,
      2.77
     ],
     "best": [
      2.33,
      3.85,
      2.9
     ],
     "books": [
      "Svenska Spel",
      "Svenska Spel",
      "Svenska Spel"
     ],
     "pick": null,
     "value": -0.0208,
     "margin": 0.0835,
     "book_sum": 1.0338,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "B1_20261226_RAAL La Louviere_Beveren",
     "date": "2026-12-26",
     "time": "20:45",
     "home": "RAAL La Louviere",
     "away": "Beveren",
     "fair": [
      0.3496,
      0.2714,
      0.3789
     ],
     "elo": [
      0.393,
      0.2652,
      0.3417
     ],
     "avg": [
      2.62,
      3.31,
      2.44
     ],
     "best": [
      2.78,
      3.45,
      2.75
     ],
     "books": [
      "Nordic Bet",
      "ATG",
      "ATG"
     ],
     "pick": "A",
     "value": 0.0421,
     "margin": 0.0931,
     "book_sum": 1.0132,
     "arb": false,
     "check": false,
     "stake": 0.006,
     "ou": null
    },
    {
     "id": "B1_20261226_Standard_St. Gilloise",
     "date": "2026-12-26",
     "time": "20:45",
     "home": "Standard",
     "away": "St. Gilloise",
     "fair": [
      0.1525,
      0.2104,
      0.6371
     ],
     "elo": [
      0.1546,
      0.2293,
      0.6161
     ],
     "avg": [
      5.55,
      4.14,
      1.51
     ],
     "best": [
      6.0,
      4.4,
      1.56
     ],
     "books": [
      "ATG",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": -0.0061,
     "margin": 0.085,
     "book_sum": 1.035,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "B1_20261227_Anderlecht_St Truiden",
     "date": "2026-12-27",
     "time": "13:30",
     "home": "Anderlecht",
     "away": "St Truiden",
     "fair": [
      0.5212,
      0.2338,
      0.245
     ],
     "elo": [
      0.5388,
      0.2442,
      0.217
     ],
     "avg": [
      1.81,
      3.74,
      3.59
     ],
     "best": [
      1.92,
      4.0,
      4.0
     ],
     "books": [
      "Nordic Bet",
      "ATG",
      "ATG"
     ],
     "pick": null,
     "value": 0.0007,
     "margin": 0.0996,
     "book_sum": 1.0208,
     "arb": false,
     "check": false,
     "stake": 0.0,
     "ou": null
    },
    {
     "id": "B1_20261227_Genk_Lommel SK",
     "date": "2026-12-27",
     "time": "16:00",
     "home": "Genk",
     "away": "Lommel SK",
     "fair": [
      0.7467,
      0.1508,
      0.1025
     ],
     "elo": [
      0.5756,
      0.235,
      0.1894
     ],
     "avg": [
      1.29,
      5.31,
      7.46
     ],
     "best": [
      1.36,
      6.1,
      9.5
     ],
     "books": [
      "Hajper",
      "ATG",
      "ATG"
     ],
     "pick": "H",
     "value": 0.0155,
     "margin": 0.0951,
     "book_sum": 1.0045,
     "arb": false,
     "check": false,
     "stake": 0.0108,
     "ou": null
    }
   ],
   "odds_at": "2026-12-20 16:17",
   "track": {
    "n": 3,
    "clv": 0.05034577557475598,
    "roi": -0.5166666666666667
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
   "date": "2026-12-18",
   "league": "E1",
   "home": "West Brom",
   "away": "Sheffield United",
   "pick": "A",
   "odds": 4.0,
   "result": "2–0",
   "clv": -0.0288,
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
    "n": 54,
    "clv": -0.013525670479543261,
    "se": 0.008578238815263345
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
