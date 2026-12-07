{
  "exportSchema": "mtf-riemann-kaggle-dataset-v2",
  "exportedAtIso": "2026-12-07T19:40:06.744Z",
  "exportScope": "ALL",
  "activeAssetKey": "XAUUSD",
  "assetKey": "ALL",
  "symbol": "ALL (9 Activos)",
  "configuredAssets": [
    "XAUUSD",
    "BTCUSD",
    "ETHUSD",
    "NAS100",
    "USOIL",
    "EURUSD",
    "GBPUSD",
    "USDJPY",
    "USDCHF"
  ],
  "hardLocks": {
    "maxDisplacementPips": 5,
    "minLockInTpUsdAt01Lot": 5
  },
  "riemannReference": {
    "repo": "leanprover-community/riemann-hypothesis",
    "upstream": "leanprover-community/riemann-hypothesis",
    "commitSha": "ab8b479d00",
    "metrics": {
      "criticalStripOscillationIndex": 56.8,
      "gueFitPct": 18,
      "poissonFitPct": 82,
      "spectralSpacingVariance": 0.943,
      "zeroCrossingRatePct": 50,
      "hurstPersistenceEst": 0.558,
      "regimeClassification": "DISPERSION_RUIDOSA",
      "summaryNote": "Distribución cercana a Poisson con alta varianza de espaciado: riesgo de latigazo y barrido."
    }
  },
  "timeMachineSummary": {
    "direction": "COMPRA",
    "favorableProbabilityPct": 39,
    "lossRiskPct": 37.7,
    "dispersionPips": 50.9,
    "expectancyR": 1.01,
    "expectancyUsdAt01Lot": 2.52,
    "threeExits": {
      "targetExit": {
        "label": "Salida por Objetivo (TP Lock-In)",
        "price": 4050.8,
        "pips": 3091.7,
        "usdAt01Lot": 309.17,
        "probabilityPct": 0,
        "medianBarsToHit": null,
        "meets5UsdFloor": true
      },
      "conditionExit": {
        "label": "Salida por Condición / Estructura",
        "triggerCondition": "Pérdida de impulso tras alcanzar zona EMA 20-50 / VWAP intermedia",
        "price": 3825.03,
        "pips": 834,
        "usdAt01Lot": 83.4,
        "probabilityPct": 0,
        "medianBarsToHit": null
      },
      "lossLimitExit": {
        "label": "Límite de Pérdida (Invalidación SL)",
        "price": 3739.13,
        "pips": 25,
        "usdAt01Lot": -2.5,
        "probabilityPct": 35.4,
        "medianBarsToHit": 7
      }
    }
  },
  "nucleusEvolution": {
    "globalLevel": 6,
    "globalXp": 1155,
    "assetRecordPips": 1228.5,
    "assetWinsOver5Usd": 1,
    "calibratedParams": {
      "mtfGlobalWeightMult": 1.011,
      "dual5x5WeightMult": 1.094,
      "sevenEnginesWeightMult": 1.101,
      "volumeOrderFlowWeightMult": 1.061,
      "gaussRegressionWeightMult": 1.061,
      "emaChannelWeightMult": 1.113,
      "pullbackToleranceMult": 1,
      "tpProjectionMult": 1.115,
      "confidenceCalibrationBonusPct": 3.71
    }
  },
  "candlesTail": [
    {
      "time": 1796665260,
      "open": 3728.44,
      "high": 3728.44,
      "low": 3726.44,
      "close": 3727.54,
      "volume": 86,
      "delta": -28
    },
    {
      "time": 1796665320,
      "open": 3727.94,
      "high": 3728.94,
      "low": 3726.94,
      "close": 3727.14,
      "volume": 64,
      "delta": -18
    },
    {
      "time": 1796665380,
      "open": 3726.84,
      "high": 3727.94,
      "low": 3726.04,
      "close": 3726.94,
      "volume": 81,
      "delta": 3
    },
    {
      "time": 1796665440,
      "open": 3727.54,
      "high": 3730.24,
      "low": 3727.34,
      "close": 3727.54,
      "volume": 112,
      "delta": 0
    },
    {
      "time": 1796665500,
      "open": 3728.04,
      "high": 3728.14,
      "low": 3726.04,
      "close": 3727.14,
      "volume": 95,
      "delta": -29
    },
    {
      "time": 1796665560,
      "open": 3727.74,
      "high": 3728.54,
      "low": 3726.34,
      "close": 3726.94,
      "volume": 61,
      "delta": -15
    },
    {
      "time": 1796665620,
      "open": 3727.04,
      "high": 3727.44,
      "low": 3726.64,
      "close": 3727.44,
      "volume": 30,
      "delta": 10
    },
    {
      "time": 1796665680,
      "open": 3728.14,
      "high": 3728.84,
      "low": 3727.84,
      "close": 3728.44,
      "volume": 92,
      "delta": 20
    },
    {
      "time": 1796665740,
      "open": 3728.44,
      "high": 3729.54,
      "low": 3728.04,
      "close": 3729.04,
      "volume": 99,
      "delta": 27
    },
    {
      "time": 1796665800,
      "open": 3729.34,
      "high": 3730.14,
      "low": 3729.24,
      "close": 3729.64,
      "volume": 226,
      "delta": 52
    },
    {
      "time": 1796665860,
      "open": 3730.04,
      "high": 3732.64,
      "low": 3729.84,
      "close": 3732.14,
      "volume": 133,
      "delta": 69
    },
    {
      "time": 1796665920,
      "open": 3732.14,
      "high": 3732.34,
      "low": 3730.84,
      "close": 3731.14,
      "volume": 57,
      "delta": -27
    },
    {
      "time": 1796665980,
      "open": 3730.54,
      "high": 3731.54,
      "low": 3730.54,
      "close": 3731.14,
      "volume": 73,
      "delta": 31
    },
    {
      "time": 1796666040,
      "open": 3731.14,
      "high": 3732.24,
      "low": 3730.94,
      "close": 3731.04,
      "volume": 44,
      "delta": -2
    },
    {
      "time": 1796666100,
      "open": 3731.04,
      "high": 3731.84,
      "low": 3731.04,
      "close": 3731.34,
      "volume": 43,
      "delta": 11
    },
    {
      "time": 1796666160,
      "open": 3731.54,
      "high": 3733.04,
      "low": 3731.44,
      "close": 3731.94,
      "volume": 108,
      "delta": 18
    },
    {
      "time": 1796666220,
      "open": 3731.64,
      "high": 3732.64,
      "low": 3730.74,
      "close": 3731.64,
      "volume": 39,
      "delta": 1
    },
    {
      "time": 1796666280,
      "open": 3731.14,
      "high": 3732.64,
      "low": 3731.14,
      "close": 3732.24,
      "volume": 40,
      "delta": 20
    },
    {
      "time": 1796666340,
      "open": 3732.84,
      "high": 3732.94,
      "low": 3730.74,
      "close": 3730.74,
      "volume": 61,
      "delta": -39
    },
    {
      "time": 1796666400,
      "open": 3730.74,
      "high": 3732.34,
      "low": 3730.74,
      "close": 3731.84,
      "volume": 39,
      "delta": 19
    },
    {
      "time": 1796666460,
      "open": 3732.24,
      "high": 3732.74,
      "low": 3731.44,
      "close": 3731.74,
      "volume": 35,
      "delta": -9
    },
    {
      "time": 1796666520,
      "open": 3731.84,
      "high": 3732.14,
      "low": 3728.84,
      "close": 3729.04,
      "volume": 77,
      "delta": -45
    },
    {
      "time": 1796666580,
      "open": 3729.04,
      "high": 3729.54,
      "low": 3728.24,
      "close": 3729.44,
      "volume": 86,
      "delta": 18
    },
    {
      "time": 1796666640,
      "open": 3729.54,
      "high": 3730.04,
      "low": 3728.14,
      "close": 3728.44,
      "volume": 51,
      "delta": -21
    },
    {
      "time": 1796666700,
      "open": 3728.54,
      "high": 3729.14,
      "low": 3728.44,
      "close": 3728.54,
      "volume": 23,
      "delta": 1
    },
    {
      "time": 1796666760,
      "open": 3728.74,
      "high": 3729.74,
      "low": 3728.54,
      "close": 3728.84,
      "volume": 43,
      "delta": 3
    },
    {
      "time": 1796666820,
      "open": 3729.14,
      "high": 3730.84,
      "low": 3729.14,
      "close": 3729.84,
      "volume": 43,
      "delta": 13
    },
    {
      "time": 1796666880,
      "open": 3730.04,
      "high": 3730.04,
      "low": 3728.44,
      "close": 3728.74,
      "volume": 40,
      "delta": -22
    },
    {
      "time": 1796666940,
      "open": 3728.64,
      "high": 3729.54,
      "low": 3728.24,
      "close": 3729.54,
      "volume": 36,
      "delta": 18
    },
    {
      "time": 1796667000,
      "open": 3729.64,
      "high": 3730.44,
      "low": 3728.64,
      "close": 3728.74,
      "volume": 35,
      "delta": -13
    },
    {
      "time": 1796667060,
      "open": 3728.94,
      "high": 3729.34,
      "low": 3728.64,
      "close": 3728.84,
      "volume": 22,
      "delta": -2
    },
    {
      "time": 1796667120,
      "open": 3728.84,
      "high": 3731.64,
      "low": 3728.54,
      "close": 3731.04,
      "volume": 87,
      "delta": 43
    },
    {
      "time": 1796667180,
      "open": 3731.14,
      "high": 3731.34,
      "low": 3730.54,
      "close": 3731.24,
      "volume": 42,
      "delta": 4
    },
    {
      "time": 1796667240,
      "open": 3731.14,
      "high": 3731.94,
      "low": 3729.24,
      "close": 3729.24,
      "volume": 98,
      "delta": -48
    },
    {
      "time": 1796667300,
      "open": 3729.44,
      "high": 3730.64,
      "low": 3729.34,
      "close": 3730.64,
      "volume": 62,
      "delta": 40
    },
    {
      "time": 1796667360,
      "open": 3730.94,
      "high": 3730.94,
      "low": 3729.74,
      "close": 3730.24,
      "volume": 40,
      "delta": -16
    },
    {
      "time": 1796667420,
      "open": 3730.34,
      "high": 3730.64,
      "low": 3730.04,
      "close": 3730.64,
      "volume": 23,
      "delta": 9
    },
    {
      "time": 1796667480,
      "open": 3731.24,
      "high": 3732.14,
      "low": 3731.14,
      "close": 3731.74,
      "volume": 99,
      "delta": 35
    },
    {
      "time": 1796667540,
      "open": 3731.84,
      "high": 3732.04,
      "low": 3730.34,
      "close": 3731.14,
      "volume": 221,
      "delta": -63
    },
    {
      "time": 1796667600,
      "open": 3730.94,
      "high": 3731.04,
      "low": 3729.44,
      "close": 3729.94,
      "volume": 95,
      "delta": -41
    },
    {
      "time": 1796667660,
      "open": 3729.84,
      "high": 3730.14,
      "low": 3729.74,
      "close": 3729.74,
      "volume": 21,
      "delta": -3
    },
    {
      "time": 1796667720,
      "open": 3730.24,
      "high": 3731.54,
      "low": 3730.24,
      "close": 3731.24,
      "volume": 30,
      "delta": 16
    },
    {
      "time": 1796667780,
      "open": 3731.54,
      "high": 3732.54,
      "low": 3731.14,
      "close": 3731.94,
      "volume": 25,
      "delta": 5
    },
    {
      "time": 1796667840,
      "open": 3731.94,
      "high": 3732.44,
      "low": 3731.74,
      "close": 3731.74,
      "volume": 48,
      "delta": -10
    },
    {
      "time": 1796667900,
      "open": 3731.94,
      "high": 3733.54,
      "low": 3731.14,
      "close": 3733.54,
      "volume": 131,
      "delta": 61
    },
    {
      "time": 1796667960,
      "open": 3733.44,
      "high": 3736.24,
      "low": 3733.34,
      "close": 3735.84,
      "volume": 154,
      "delta": 90
    },
    {
      "time": 1796668020,
      "open": 3735.54,
      "high": 3738.04,
      "low": 3735.34,
      "close": 3737.04,
      "volume": 280,
      "delta": 108
    },
    {
      "time": 1796668080,
      "open": 3736.94,
      "high": 3737.44,
      "low": 3735.84,
      "close": 3735.84,
      "volume": 77,
      "delta": -37
    },
    {
      "time": 1796668140,
      "open": 3735.64,
      "high": 3736.34,
      "low": 3735.54,
      "close": 3736.04,
      "volume": 50,
      "delta": 18
    },
    {
      "time": 1796668200,
      "open": 3736.34,
      "high": 3737.74,
      "low": 3736.14,
      "close": 3736.74,
      "volume": 108,
      "delta": 18
    },
    {
      "time": 1796668260,
      "open": 3736.64,
      "high": 3737.44,
      "low": 3736.64,
      "close": 3736.74,
      "volume": 43,
      "delta": 3
    },
    {
      "time": 1796668320,
      "open": 3736.84,
      "high": 3737.74,
      "low": 3736.44,
      "close": 3737.74,
      "volume": 73,
      "delta": 35
    },
    {
      "time": 1796668380,
      "open": 3738.24,
      "high": 3739.94,
      "low": 3737.84,
      "close": 3739.24,
      "volume": 118,
      "delta": 40
    },
    {
      "time": 1796668440,
      "open": 3738.64,
      "high": 3739.44,
      "low": 3738.14,
      "close": 3738.34,
      "volume": 137,
      "delta": -23
    },
    {
      "time": 1796668500,
      "open": 3738.24,
      "high": 3740.94,
      "low": 3738.14,
      "close": 3738.14,
      "volume": 200,
      "delta": -6
    },
    {
      "time": 1796668560,
      "open": 3738.44,
      "high": 3740.24,
      "low": 3738.34,
      "close": 3739.44,
      "volume": 143,
      "delta": 53
    },
    {
      "time": 1796668620,
      "open": 3739.24,
      "high": 3739.44,
      "low": 3738.14,
      "close": 3738.24,
      "volume": 461,
      "delta": -249
    },
    {
      "time": 1796668680,
      "open": 3737.94,
      "high": 3739.24,
      "low": 3737.74,
      "close": 3738.64,
      "volume": 716,
      "delta": 234
    },
    {
      "time": 1796668740,
      "open": 3739.04,
      "high": 3740.54,
      "low": 3738.14,
      "close": 3739.74,
      "volume": 105,
      "delta": 21
    },
    {
      "time": 1796668800,
      "open": 3739.94,
      "high": 3740.34,
      "low": 3739.44,
      "close": 3740.14,
      "volume": 49,
      "delta": 7
    },
    {
      "time": 1796668860,
      "open": 3740.04,
      "high": 3741.74,
      "low": 3739.74,
      "close": 3741.34,
      "volume": 144,
      "delta": 66
    },
    {
      "time": 1796668920,
      "open": 3741.64,
      "high": 3743.14,
      "low": 3740.74,
      "close": 3742.44,
      "volume": 147,
      "delta": 35
    },
    {
      "time": 1796668980,
      "open": 3742.14,
      "high": 3744.44,
      "low": 3741.74,
      "close": 3744.24,
      "volume": 161,
      "delta": 87
    },
    {
      "time": 1796669040,
      "open": 3743.94,
      "high": 3744.14,
      "low": 3742.14,
      "close": 3742.24,
      "volume": 99,
      "delta": -59
    },
    {
      "time": 1796669100,
      "open": 3742.44,
      "high": 3742.94,
      "low": 3741.64,
      "close": 3742.34,
      "volume": 92,
      "delta": -4
    },
    {
      "time": 1796669160,
      "open": 3742.54,
      "high": 3743.04,
      "low": 3741.14,
      "close": 3743.04,
      "volume": 76,
      "delta": 14
    },
    {
      "time": 1796669220,
      "open": 3743.14,
      "high": 3744.24,
      "low": 3743.04,
      "close": 3743.04,
      "volume": 60,
      "delta": -4
    },
    {
      "time": 1796669280,
      "open": 3742.84,
      "high": 3743.84,
      "low": 3742.74,
      "close": 3743.24,
      "volume": 51,
      "delta": 13
    },
    {
      "time": 1796669340,
      "open": 3743.14,
      "high": 3743.84,
      "low": 3742.24,
      "close": 3742.84,
      "volume": 49,
      "delta": -7
    },
    {
      "time": 1796669400,
      "open": 3742.14,
      "high": 3743.44,
      "low": 3742.14,
      "close": 3743.44,
      "volume": 29,
      "delta": 19
    },
    {
      "time": 1796669460,
      "open": 3743.64,
      "high": 3744.54,
      "low": 3743.64,
      "close": 3744.14,
      "volume": 41,
      "delta": 15
    },
    {
      "time": 1796669520,
      "open": 3745.34,
      "high": 3746.74,
      "low": 3744.64,
      "close": 3745.24,
      "volume": 229,
      "delta": -7
    },
    {
      "time": 1796669580,
      "open": 3744.94,
      "high": 3745.74,
      "low": 3744.64,
      "close": 3745.04,
      "volume": 60,
      "delta": 4
    },
    {
      "time": 1796669640,
      "open": 3745.14,
      "high": 3745.24,
      "low": 3743.44,
      "close": 3744.24,
      "volume": 39,
      "delta": -13
    },
    {
      "time": 1796669700,
      "open": 3744.54,
      "high": 3745.24,
      "low": 3744.14,
      "close": 3744.14,
      "volume": 49,
      "delta": -13
    },
    {
      "time": 1796669760,
      "open": 3744.34,
      "high": 3744.64,
      "low": 3742.74,
      "close": 3743.14,
      "volume": 33,
      "delta": -15
    },
    {
      "time": 1796669820,
      "open": 3743.24,
      "high": 3743.44,
      "low": 3742.24,
      "close": 3742.94,
      "volume": 43,
      "delta": -7
    },
    {
      "time": 1796669880,
      "open": 3742.24,
      "high": 3742.54,
      "low": 3740.34,
      "close": 3741.24,
      "volume": 101,
      "delta": -33
    },
    {
      "time": 1796669940,
      "open": 3741.04,
      "high": 3742.04,
      "low": 3740.04,
      "close": 3740.44,
      "volume": 57,
      "delta": -11
    },
    {
      "time": 1796670000,
      "open": 3740.24,
      "high": 3740.54,
      "low": 3739.04,
      "close": 3739.34,
      "volume": 46,
      "delta": -20
    },
    {
      "time": 1796670060,
      "open": 3739.24,
      "high": 3740.14,
      "low": 3738.74,
      "close": 3738.94,
      "volume": 109,
      "delta": -17
    },
    {
      "time": 1796670120,
      "open": 3739.04,
      "high": 3739.74,
      "low": 3737.64,
      "close": 3737.84,
      "volume": 99,
      "delta": -39
    },
    {
      "time": 1796670180,
      "open": 3738.04,
      "high": 3738.24,
      "low": 3736.84,
      "close": 3737.14,
      "volume": 98,
      "delta": -44
    },
    {
      "time": 1796670240,
      "open": 3737.54,
      "high": 3737.64,
      "low": 3736.34,
      "close": 3736.74,
      "volume": 50,
      "delta": -22
    },
    {
      "time": 1796670300,
      "open": 3736.94,
      "high": 3737.04,
      "low": 3735.54,
      "close": 3735.94,
      "volume": 85,
      "delta": -39
    },
    {
      "time": 1796670360,
      "open": 3736.14,
      "high": 3736.64,
      "low": 3735.74,
      "close": 3736.24,
      "volume": 64,
      "delta": 4
    },
    {
      "time": 1796670420,
      "open": 3736.14,
      "high": 3738.04,
      "low": 3735.74,
      "close": 3737.74,
      "volume": 94,
      "delta": 46
    },
    {
      "time": 1796670480,
      "open": 3737.54,
      "high": 3738.44,
      "low": 3736.44,
      "close": 3736.44,
      "volume": 92,
      "delta": -36
    },
    {
      "time": 1796670540,
      "open": 3736.34,
      "high": 3737.54,
      "low": 3735.84,
      "close": 3737.34,
      "volume": 56,
      "delta": 24
    },
    {
      "time": 1796670600,
      "open": 3738.34,
      "high": 3738.54,
      "low": 3737.84,
      "close": 3738.54,
      "volume": 57,
      "delta": 11
    },
    {
      "time": 1796670660,
      "open": 3738.74,
      "high": 3740.74,
      "low": 3738.44,
      "close": 3740.64,
      "volume": 92,
      "delta": 54
    },
    {
      "time": 1796670720,
      "open": 3740.24,
      "high": 3740.44,
      "low": 3738.84,
      "close": 3738.84,
      "volume": 62,
      "delta": -38
    },
    {
      "time": 1796670780,
      "open": 3738.74,
      "high": 3739.64,
      "low": 3738.44,
      "close": 3739.64,
      "volume": 27,
      "delta": 15
    },
    {
      "time": 1796670840,
      "open": 3739.84,
      "high": 3739.84,
      "low": 3738.74,
      "close": 3738.94,
      "volume": 26,
      "delta": -14
    },
    {
      "time": 1796670900,
      "open": 3738.94,
      "high": 3740.54,
      "low": 3738.94,
      "close": 3739.94,
      "volume": 57,
      "delta": 25
    },
    {
      "time": 1796670960,
      "open": 3740.24,
      "high": 3742.44,
      "low": 3739.54,
      "close": 3740.34,
      "volume": 198,
      "delta": 4
    },
    {
      "time": 1796671020,
      "open": 3740.44,
      "high": 3740.84,
      "low": 3740.24,
      "close": 3740.44,
      "volume": 31,
      "delta": 1
    },
    {
      "time": 1796671080,
      "open": 3740.04,
      "high": 3742.14,
      "low": 3739.94,
      "close": 3741.54,
      "volume": 59,
      "delta": 29
    },
    {
      "time": 1796671140,
      "open": 3741.04,
      "high": 3743.04,
      "low": 3740.64,
      "close": 3742.24,
      "volume": 41,
      "delta": 15
    },
    {
      "time": 1796671200,
      "open": 3741.64,
      "high": 3742.74,
      "low": 3741.24,
      "close": 3742.44,
      "volume": 22,
      "delta": 8
    },
    {
      "time": 1796671260,
      "open": 3742.34,
      "high": 3743.14,
      "low": 3742.04,
      "close": 3742.34,
      "volume": 30,
      "delta": 0
    },
    {
      "time": 1796671320,
      "open": 3742.74,
      "high": 3743.44,
      "low": 3741.94,
      "close": 3741.94,
      "volume": 54,
      "delta": -20
    },
    {
      "time": 1796671380,
      "open": 3741.94,
      "high": 3742.74,
      "low": 3741.14,
      "close": 3741.14,
      "volume": 105,
      "delta": -37
    },
    {
      "time": 1796671440,
      "open": 3741.04,
      "high": 3742.14,
      "low": 3741.04,
      "close": 3742.04,
      "volume": 28,
      "delta": 18
    },
    {
      "time": 1796671500,
      "open": 3742.14,
      "high": 3742.84,
      "low": 3741.74,
      "close": 3741.74,
      "volume": 98,
      "delta": -24
    },
    {
      "time": 1796671560,
      "open": 3741.94,
      "high": 3742.24,
      "low": 3741.34,
      "close": 3741.64,
      "volume": 35,
      "delta": -9
    },
    {
      "time": 1796671620,
      "open": 3741.64,
      "high": 3741.74,
      "low": 3741.14,
      "close": 3741.14,
      "volume": 31,
      "delta": -19
    },
    {
      "time": 1796671680,
      "open": 3741.34,
      "high": 3741.74,
      "low": 3741.34,
      "close": 3741.74,
      "volume": 10,
      "delta": 6
    },
    {
      "time": 1796671740,
      "open": 3741.24,
      "high": 3741.34,
      "low": 3738.94,
      "close": 3739.04,
      "volume": 68,
      "delta": -44
    },
    {
      "time": 1796671800,
      "open": 3739.44,
      "high": 3739.64,
      "low": 3738.64,
      "close": 3739.44,
      "volume": 31,
      "delta": 1
    },
    {
      "time": 1796671860,
      "open": 3739.44,
      "high": 3739.74,
      "low": 3738.84,
      "close": 3739.64,
      "volume": 31,
      "delta": 5
    },
    {
      "time": 1796671920,
      "open": 3739.24,
      "high": 3739.24,
      "low": 3738.54,
      "close": 3738.54,
      "volume": 11,
      "delta": -7
    },
    {
      "time": 1796671980,
      "open": 3738.64,
      "high": 3740.44,
      "low": 3738.34,
      "close": 3740.24,
      "volume": 27,
      "delta": 15
    },
    {
      "time": 1796672040,
      "open": 3740.74,
      "high": 3742.04,
      "low": 3740.64,
      "close": 3742.04,
      "volume": 33,
      "delta": 21
    },
    {
      "time": 1796672100,
      "open": 3742.04,
      "high": 3742.34,
      "low": 3741.44,
      "close": 3741.44,
      "volume": 60,
      "delta": -28
    },
    {
      "time": 1796672160,
      "open": 3741.44,
      "high": 3742.08,
      "low": 3740.74,
      "close": 3742.08,
      "volume": 115,
      "delta": 3
    },
    {
      "time": 1796672220,
      "open": 3742.08,
      "high": 3742.98,
      "low": 3741.77,
      "close": 3742.98,
      "volume": 408,
      "delta": 286
    },
    {
      "time": 1796672280,
      "open": 3742.98,
      "high": 3742.99,
      "low": 3741.81,
      "close": 3741.88,
      "volume": 451,
      "delta": 19
    },
    {
      "time": 1796672340,
      "open": 3741.88,
      "high": 3742.07,
      "low": 3740.72,
      "close": 3741.26,
      "volume": 372,
      "delta": 21
    },
    {
      "time": 1796672400,
      "open": 3741.26,
      "high": 3741.63,
      "low": 3741.26,
      "close": 3741.63,
      "volume": 101,
      "delta": 10
    }
  ],
  "assets": {
    "XAUUSD": {
      "assetKey": "XAUUSD",
      "symbol": "XAU/USD",
      "category": "COMMODITY",
      "pipScale": 0.1,
      "spotPrice": 3741.63,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 61.7,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 56.8,
        "gueFitPct": 18,
        "poissonFitPct": 82,
        "spectralSpacingVariance": 0.943,
        "zeroCrossingRatePct": 50,
        "hurstPersistenceEst": 0.558,
        "regimeClassification": "DISPERSION_RUIDOSA",
        "summaryNote": "Distribución cercana a Poisson con alta varianza de espaciado: riesgo de latigazo y barrido."
      },
      "timeMachineSummary": {
        "direction": "COMPRA",
        "favorableProbabilityPct": 39,
        "lossRiskPct": 37.7,
        "dispersionPips": 50.9,
        "expectancyR": 1.01,
        "expectancyUsdAt01Lot": 2.52
      },
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 1228.5,
        "assetWinsOver5Usd": 1,
        "totalConsolidatedPips": 65.9
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 3744.34,
          "high": 3744.64,
          "low": 3742.74,
          "close": 3743.14,
          "volume": 33,
          "delta": -15
        },
        {
          "time": 1796669820,
          "open": 3743.24,
          "high": 3743.44,
          "low": 3742.24,
          "close": 3742.94,
          "volume": 43,
          "delta": -7
        },
        {
          "time": 1796669880,
          "open": 3742.24,
          "high": 3742.54,
          "low": 3740.34,
          "close": 3741.24,
          "volume": 101,
          "delta": -33
        },
        {
          "time": 1796669940,
          "open": 3741.04,
          "high": 3742.04,
          "low": 3740.04,
          "close": 3740.44,
          "volume": 57,
          "delta": -11
        },
        {
          "time": 1796670000,
          "open": 3740.24,
          "high": 3740.54,
          "low": 3739.04,
          "close": 3739.34,
          "volume": 46,
          "delta": -20
        },
        {
          "time": 1796670060,
          "open": 3739.24,
          "high": 3740.14,
          "low": 3738.74,
          "close": 3738.94,
          "volume": 109,
          "delta": -17
        },
        {
          "time": 1796670120,
          "open": 3739.04,
          "high": 3739.74,
          "low": 3737.64,
          "close": 3737.84,
          "volume": 99,
          "delta": -39
        },
        {
          "time": 1796670180,
          "open": 3738.04,
          "high": 3738.24,
          "low": 3736.84,
          "close": 3737.14,
          "volume": 98,
          "delta": -44
        },
        {
          "time": 1796670240,
          "open": 3737.54,
          "high": 3737.64,
          "low": 3736.34,
          "close": 3736.74,
          "volume": 50,
          "delta": -22
        },
        {
          "time": 1796670300,
          "open": 3736.94,
          "high": 3737.04,
          "low": 3735.54,
          "close": 3735.94,
          "volume": 85,
          "delta": -39
        },
        {
          "time": 1796670360,
          "open": 3736.14,
          "high": 3736.64,
          "low": 3735.74,
          "close": 3736.24,
          "volume": 64,
          "delta": 4
        },
        {
          "time": 1796670420,
          "open": 3736.14,
          "high": 3738.04,
          "low": 3735.74,
          "close": 3737.74,
          "volume": 94,
          "delta": 46
        },
        {
          "time": 1796670480,
          "open": 3737.54,
          "high": 3738.44,
          "low": 3736.44,
          "close": 3736.44,
          "volume": 92,
          "delta": -36
        },
        {
          "time": 1796670540,
          "open": 3736.34,
          "high": 3737.54,
          "low": 3735.84,
          "close": 3737.34,
          "volume": 56,
          "delta": 24
        },
        {
          "time": 1796670600,
          "open": 3738.34,
          "high": 3738.54,
          "low": 3737.84,
          "close": 3738.54,
          "volume": 57,
          "delta": 11
        },
        {
          "time": 1796670660,
          "open": 3738.74,
          "high": 3740.74,
          "low": 3738.44,
          "close": 3740.64,
          "volume": 92,
          "delta": 54
        },
        {
          "time": 1796670720,
          "open": 3740.24,
          "high": 3740.44,
          "low": 3738.84,
          "close": 3738.84,
          "volume": 62,
          "delta": -38
        },
        {
          "time": 1796670780,
          "open": 3738.74,
          "high": 3739.64,
          "low": 3738.44,
          "close": 3739.64,
          "volume": 27,
          "delta": 15
        },
        {
          "time": 1796670840,
          "open": 3739.84,
          "high": 3739.84,
          "low": 3738.74,
          "close": 3738.94,
          "volume": 26,
          "delta": -14
        },
        {
          "time": 1796670900,
          "open": 3738.94,
          "high": 3740.54,
          "low": 3738.94,
          "close": 3739.94,
          "volume": 57,
          "delta": 25
        },
        {
          "time": 1796670960,
          "open": 3740.24,
          "high": 3742.44,
          "low": 3739.54,
          "close": 3740.34,
          "volume": 198,
          "delta": 4
        },
        {
          "time": 1796671020,
          "open": 3740.44,
          "high": 3740.84,
          "low": 3740.24,
          "close": 3740.44,
          "volume": 31,
          "delta": 1
        },
        {
          "time": 1796671080,
          "open": 3740.04,
          "high": 3742.14,
          "low": 3739.94,
          "close": 3741.54,
          "volume": 59,
          "delta": 29
        },
        {
          "time": 1796671140,
          "open": 3741.04,
          "high": 3743.04,
          "low": 3740.64,
          "close": 3742.24,
          "volume": 41,
          "delta": 15
        },
        {
          "time": 1796671200,
          "open": 3741.64,
          "high": 3742.74,
          "low": 3741.24,
          "close": 3742.44,
          "volume": 22,
          "delta": 8
        },
        {
          "time": 1796671260,
          "open": 3742.34,
          "high": 3743.14,
          "low": 3742.04,
          "close": 3742.34,
          "volume": 30,
          "delta": 0
        },
        {
          "time": 1796671320,
          "open": 3742.74,
          "high": 3743.44,
          "low": 3741.94,
          "close": 3741.94,
          "volume": 54,
          "delta": -20
        },
        {
          "time": 1796671380,
          "open": 3741.94,
          "high": 3742.74,
          "low": 3741.14,
          "close": 3741.14,
          "volume": 105,
          "delta": -37
        },
        {
          "time": 1796671440,
          "open": 3741.04,
          "high": 3742.14,
          "low": 3741.04,
          "close": 3742.04,
          "volume": 28,
          "delta": 18
        },
        {
          "time": 1796671500,
          "open": 3742.14,
          "high": 3742.84,
          "low": 3741.74,
          "close": 3741.74,
          "volume": 98,
          "delta": -24
        },
        {
          "time": 1796671560,
          "open": 3741.94,
          "high": 3742.24,
          "low": 3741.34,
          "close": 3741.64,
          "volume": 35,
          "delta": -9
        },
        {
          "time": 1796671620,
          "open": 3741.64,
          "high": 3741.74,
          "low": 3741.14,
          "close": 3741.14,
          "volume": 31,
          "delta": -19
        },
        {
          "time": 1796671680,
          "open": 3741.34,
          "high": 3741.74,
          "low": 3741.34,
          "close": 3741.74,
          "volume": 10,
          "delta": 6
        },
        {
          "time": 1796671740,
          "open": 3741.24,
          "high": 3741.34,
          "low": 3738.94,
          "close": 3739.04,
          "volume": 68,
          "delta": -44
        },
        {
          "time": 1796671800,
          "open": 3739.44,
          "high": 3739.64,
          "low": 3738.64,
          "close": 3739.44,
          "volume": 31,
          "delta": 1
        },
        {
          "time": 1796671860,
          "open": 3739.44,
          "high": 3739.74,
          "low": 3738.84,
          "close": 3739.64,
          "volume": 31,
          "delta": 5
        },
        {
          "time": 1796671920,
          "open": 3739.24,
          "high": 3739.24,
          "low": 3738.54,
          "close": 3738.54,
          "volume": 11,
          "delta": -7
        },
        {
          "time": 1796671980,
          "open": 3738.64,
          "high": 3740.44,
          "low": 3738.34,
          "close": 3740.24,
          "volume": 27,
          "delta": 15
        },
        {
          "time": 1796672040,
          "open": 3740.74,
          "high": 3742.04,
          "low": 3740.64,
          "close": 3742.04,
          "volume": 33,
          "delta": 21
        },
        {
          "time": 1796672100,
          "open": 3742.04,
          "high": 3742.34,
          "low": 3741.44,
          "close": 3741.44,
          "volume": 60,
          "delta": -28
        },
        {
          "time": 1796672160,
          "open": 3741.44,
          "high": 3742.08,
          "low": 3740.74,
          "close": 3742.08,
          "volume": 115,
          "delta": 3
        },
        {
          "time": 1796672220,
          "open": 3742.08,
          "high": 3742.98,
          "low": 3741.77,
          "close": 3742.98,
          "volume": 408,
          "delta": 286
        },
        {
          "time": 1796672280,
          "open": 3742.98,
          "high": 3742.99,
          "low": 3741.81,
          "close": 3741.88,
          "volume": 451,
          "delta": 19
        },
        {
          "time": 1796672340,
          "open": 3741.88,
          "high": 3742.07,
          "low": 3740.72,
          "close": 3741.26,
          "volume": 372,
          "delta": 21
        },
        {
          "time": 1796672400,
          "open": 3741.26,
          "high": 3741.63,
          "low": 3741.26,
          "close": 3741.63,
          "volume": 101,
          "delta": 10
        }
      ]
    },
    "BTCUSD": {
      "assetKey": "BTCUSD",
      "symbol": "BTC/USD",
      "category": "CRYPTO",
      "pipScale": 10,
      "spotPrice": 47672.03,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 66.6,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 53,
        "gueFitPct": 28.3,
        "poissonFitPct": 71.7,
        "spectralSpacingVariance": 2.157,
        "zeroCrossingRatePct": 10.2,
        "hurstPersistenceEst": 0.813,
        "regimeClassification": "DISPERSION_RUIDOSA",
        "summaryNote": "Distribución cercana a Poisson con alta varianza de espaciado: riesgo de latigazo y barrido."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 147.7,
        "assetWinsOver5Usd": 0,
        "totalConsolidatedPips": 0
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 48128.33,
          "high": 48163.11,
          "low": 48068.42,
          "close": 48080.76,
          "volume": 123,
          "delta": -39
        },
        {
          "time": 1796669820,
          "open": 48080.76,
          "high": 48082.38,
          "low": 48026.16,
          "close": 48038.05,
          "volume": 108,
          "delta": -68
        },
        {
          "time": 1796669880,
          "open": 48038.05,
          "high": 48056.87,
          "low": 47966.69,
          "close": 48002.2,
          "volume": 104,
          "delta": -22
        },
        {
          "time": 1796669940,
          "open": 48002.2,
          "high": 48004.74,
          "low": 47964.1,
          "close": 47972.39,
          "volume": 79,
          "delta": -35
        },
        {
          "time": 1796670000,
          "open": 47972.39,
          "high": 47978.22,
          "low": 47940.92,
          "close": 47947.08,
          "volume": 89,
          "delta": -47
        },
        {
          "time": 1796670060,
          "open": 47947.08,
          "high": 47971.28,
          "low": 47892.21,
          "close": 47902.24,
          "volume": 105,
          "delta": -41
        },
        {
          "time": 1796670120,
          "open": 47902.24,
          "high": 47934.67,
          "low": 47853.75,
          "close": 47866.8,
          "volume": 104,
          "delta": -34
        },
        {
          "time": 1796670180,
          "open": 47866.8,
          "high": 47882.26,
          "low": 47837.35,
          "close": 47846.72,
          "volume": 60,
          "delta": -16
        },
        {
          "time": 1796670240,
          "open": 47846.72,
          "high": 47854.67,
          "low": 47788.29,
          "close": 47800.81,
          "volume": 121,
          "delta": -55
        },
        {
          "time": 1796670300,
          "open": 47800.81,
          "high": 47824.47,
          "low": 47762.79,
          "close": 47777.14,
          "volume": 79,
          "delta": -27
        },
        {
          "time": 1796670360,
          "open": 47777.14,
          "high": 47787.99,
          "low": 47748.3,
          "close": 47751.05,
          "volume": 71,
          "delta": -25
        },
        {
          "time": 1796670420,
          "open": 47751.05,
          "high": 47779.39,
          "low": 47731.06,
          "close": 47734.42,
          "volume": 58,
          "delta": -8
        },
        {
          "time": 1796670480,
          "open": 47734.42,
          "high": 47764.37,
          "low": 47682.81,
          "close": 47702.16,
          "volume": 107,
          "delta": -21
        },
        {
          "time": 1796670540,
          "open": 47702.16,
          "high": 47736.09,
          "low": 47668.52,
          "close": 47684.49,
          "volume": 93,
          "delta": -19
        },
        {
          "time": 1796670600,
          "open": 47684.49,
          "high": 47689.78,
          "low": 47614.46,
          "close": 47638.56,
          "volume": 123,
          "delta": -63
        },
        {
          "time": 1796670660,
          "open": 47638.56,
          "high": 47645.4,
          "low": 47584.91,
          "close": 47608.21,
          "volume": 109,
          "delta": -45
        },
        {
          "time": 1796670720,
          "open": 47608.21,
          "high": 47620.78,
          "low": 47556.78,
          "close": 47582.26,
          "volume": 73,
          "delta": -21
        },
        {
          "time": 1796670780,
          "open": 47582.26,
          "high": 47603.11,
          "low": 47540.62,
          "close": 47549.19,
          "volume": 76,
          "delta": -26
        },
        {
          "time": 1796670840,
          "open": 47549.19,
          "high": 47562.99,
          "low": 47493.78,
          "close": 47506.99,
          "volume": 98,
          "delta": -44
        },
        {
          "time": 1796670900,
          "open": 47506.99,
          "high": 47512.44,
          "low": 47426.42,
          "close": 47458.59,
          "volume": 111,
          "delta": -49
        },
        {
          "time": 1796670960,
          "open": 47458.59,
          "high": 47493.23,
          "low": 47423.52,
          "close": 47427.08,
          "volume": 105,
          "delta": -41
        },
        {
          "time": 1796671020,
          "open": 47427.08,
          "high": 47438.41,
          "low": 47376.8,
          "close": 47384.13,
          "volume": 87,
          "delta": -47
        },
        {
          "time": 1796671080,
          "open": 47384.13,
          "high": 47405.5,
          "low": 47350.6,
          "close": 47371.19,
          "volume": 76,
          "delta": -10
        },
        {
          "time": 1796671140,
          "open": 47371.19,
          "high": 47401.19,
          "low": 47333.26,
          "close": 47353.33,
          "volume": 58,
          "delta": -8
        },
        {
          "time": 1796671200,
          "open": 47353.33,
          "high": 47382.09,
          "low": 47343.14,
          "close": 47345.77,
          "volume": 58,
          "delta": -12
        },
        {
          "time": 1796671260,
          "open": 47345.77,
          "high": 47377.13,
          "low": 47328.38,
          "close": 47335.71,
          "volume": 85,
          "delta": -5
        },
        {
          "time": 1796671320,
          "open": 47335.71,
          "high": 47394.94,
          "low": 47325.78,
          "close": 47366.35,
          "volume": 91,
          "delta": 19
        },
        {
          "time": 1796671380,
          "open": 47366.35,
          "high": 47386.9,
          "low": 47332.93,
          "close": 47376.32,
          "volume": 74,
          "delta": 12
        },
        {
          "time": 1796671440,
          "open": 47376.32,
          "high": 47434.97,
          "low": 47356.59,
          "close": 47415.15,
          "volume": 85,
          "delta": 35
        },
        {
          "time": 1796671500,
          "open": 47415.15,
          "high": 47447.6,
          "low": 47414.35,
          "close": 47445.61,
          "volume": 101,
          "delta": 65
        },
        {
          "time": 1796671560,
          "open": 47445.61,
          "high": 47478.5,
          "low": 47436.77,
          "close": 47458.66,
          "volume": 52,
          "delta": 18
        },
        {
          "time": 1796671620,
          "open": 47458.66,
          "high": 47491.86,
          "low": 47425.24,
          "close": 47486.51,
          "volume": 104,
          "delta": 32
        },
        {
          "time": 1796671680,
          "open": 47486.51,
          "high": 47500.35,
          "low": 47450.94,
          "close": 47486.11,
          "volume": 59,
          "delta": 7
        },
        {
          "time": 1796671740,
          "open": 47486.11,
          "high": 47503.74,
          "low": 47469.66,
          "close": 47493.56,
          "volume": 50,
          "delta": 8
        },
        {
          "time": 1796671800,
          "open": 47493.56,
          "high": 47542.41,
          "low": 47470.36,
          "close": 47526.19,
          "volume": 109,
          "delta": 35
        },
        {
          "time": 1796671860,
          "open": 47526.19,
          "high": 47552.18,
          "low": 47515.07,
          "close": 47552.04,
          "volume": 75,
          "delta": 33
        },
        {
          "time": 1796671920,
          "open": 47552.04,
          "high": 47565.22,
          "low": 47516.37,
          "close": 47561.52,
          "volume": 59,
          "delta": 13
        },
        {
          "time": 1796671980,
          "open": 47561.52,
          "high": 47569.96,
          "low": 47522.51,
          "close": 47560.11,
          "volume": 61,
          "delta": 3
        },
        {
          "time": 1796672040,
          "open": 47560.11,
          "high": 47612.95,
          "low": 47537.29,
          "close": 47582.65,
          "volume": 63,
          "delta": 17
        },
        {
          "time": 1796672100,
          "open": 47582.65,
          "high": 47655.6,
          "low": 47575.5,
          "close": 47618.92,
          "volume": 86,
          "delta": 36
        },
        {
          "time": 1796672160,
          "open": 47618.92,
          "high": 47606.15,
          "low": 47567.93,
          "close": 47588.48,
          "volume": 58,
          "delta": 0
        },
        {
          "time": 1796672220,
          "open": 47588.48,
          "high": 47595.78,
          "low": 47520.17,
          "close": 47586.18,
          "volume": 55,
          "delta": 39
        },
        {
          "time": 1796672280,
          "open": 47586.18,
          "high": 47681.94,
          "low": 47580.21,
          "close": 47661.04,
          "volume": 78,
          "delta": -10
        },
        {
          "time": 1796672340,
          "open": 47661.04,
          "high": 47683.7,
          "low": 47644.55,
          "close": 47683.7,
          "volume": 46,
          "delta": 10
        },
        {
          "time": 1796672400,
          "open": 47683.7,
          "high": 47683.7,
          "low": 47672.03,
          "close": 47672.03,
          "volume": 55,
          "delta": -12
        }
      ]
    },
    "ETHUSD": {
      "assetKey": "ETHUSD",
      "symbol": "ETH/USD",
      "category": "CRYPTO",
      "pipScale": 1,
      "spotPrice": 1457.33,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 56.5,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 58,
        "gueFitPct": 39.9,
        "poissonFitPct": 60.1,
        "spectralSpacingVariance": 1.894,
        "zeroCrossingRatePct": 14.8,
        "hurstPersistenceEst": 0.726,
        "regimeClassification": "DISPERSION_RUIDOSA",
        "summaryNote": "Distribución cercana a Poisson con alta varianza de espaciado: riesgo de latigazo y barrido."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 42.6,
        "assetWinsOver5Usd": 1,
        "totalConsolidatedPips": 23.6
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 1430.53,
          "high": 1431.52,
          "low": 1429.9,
          "close": 1430.53,
          "volume": 460,
          "delta": 110
        },
        {
          "time": 1796669820,
          "open": 1430.53,
          "high": 1430.62,
          "low": 1429.38,
          "close": 1430.53,
          "volume": 463,
          "delta": 111
        },
        {
          "time": 1796669880,
          "open": 1430.53,
          "high": 1432.33,
          "low": 1429.55,
          "close": 1430.53,
          "volume": 694,
          "delta": 166
        },
        {
          "time": 1796669940,
          "open": 1430.53,
          "high": 1432.07,
          "low": 1428.54,
          "close": 1430.53,
          "volume": 494,
          "delta": 118
        },
        {
          "time": 1796670000,
          "open": 1430.53,
          "high": 1430.65,
          "low": 1428.89,
          "close": 1430.53,
          "volume": 361,
          "delta": 87
        },
        {
          "time": 1796670060,
          "open": 1430.53,
          "high": 1432.42,
          "low": 1428.51,
          "close": 1431.3,
          "volume": 461,
          "delta": 111
        },
        {
          "time": 1796670120,
          "open": 1431.3,
          "high": 1432.49,
          "low": 1429.15,
          "close": 1430.88,
          "volume": 559,
          "delta": -135
        },
        {
          "time": 1796670180,
          "open": 1430.88,
          "high": 1431.11,
          "low": 1429.58,
          "close": 1430.53,
          "volume": 523,
          "delta": -125
        },
        {
          "time": 1796670240,
          "open": 1430.53,
          "high": 1431.98,
          "low": 1429.78,
          "close": 1430.53,
          "volume": 503,
          "delta": 121
        },
        {
          "time": 1796670300,
          "open": 1430.53,
          "high": 1431.73,
          "low": 1430.14,
          "close": 1430.53,
          "volume": 320,
          "delta": 76
        },
        {
          "time": 1796670360,
          "open": 1430.53,
          "high": 1431.87,
          "low": 1428.45,
          "close": 1430.53,
          "volume": 662,
          "delta": 158
        },
        {
          "time": 1796670420,
          "open": 1430.53,
          "high": 1432.09,
          "low": 1429.03,
          "close": 1430.53,
          "volume": 606,
          "delta": 146
        },
        {
          "time": 1796670480,
          "open": 1430.53,
          "high": 1430.81,
          "low": 1429.27,
          "close": 1430.53,
          "volume": 505,
          "delta": 121
        },
        {
          "time": 1796670540,
          "open": 1430.53,
          "high": 1431.24,
          "low": 1429.53,
          "close": 1430.53,
          "volume": 427,
          "delta": 103
        },
        {
          "time": 1796670600,
          "open": 1430.53,
          "high": 1432.45,
          "low": 1429.1,
          "close": 1430.53,
          "volume": 469,
          "delta": 113
        },
        {
          "time": 1796670660,
          "open": 1430.53,
          "high": 1431.38,
          "low": 1428.48,
          "close": 1430.53,
          "volume": 646,
          "delta": 156
        },
        {
          "time": 1796670720,
          "open": 1430.53,
          "high": 1430.88,
          "low": 1428.51,
          "close": 1430.53,
          "volume": 541,
          "delta": 129
        },
        {
          "time": 1796670780,
          "open": 1430.53,
          "high": 1432.22,
          "low": 1429.31,
          "close": 1430.53,
          "volume": 372,
          "delta": 90
        },
        {
          "time": 1796670840,
          "open": 1430.53,
          "high": 1430.87,
          "low": 1429.59,
          "close": 1430.53,
          "volume": 667,
          "delta": 161
        },
        {
          "time": 1796670900,
          "open": 1430.53,
          "high": 1431.93,
          "low": 1430.01,
          "close": 1430.53,
          "volume": 270,
          "delta": 64
        },
        {
          "time": 1796670960,
          "open": 1430.53,
          "high": 1431.14,
          "low": 1429.58,
          "close": 1430.53,
          "volume": 545,
          "delta": 131
        },
        {
          "time": 1796671020,
          "open": 1430.53,
          "high": 1430.96,
          "low": 1429.82,
          "close": 1430.53,
          "volume": 352,
          "delta": 84
        },
        {
          "time": 1796671080,
          "open": 1430.53,
          "high": 1432.68,
          "low": 1428.95,
          "close": 1430.53,
          "volume": 317,
          "delta": 77
        },
        {
          "time": 1796671140,
          "open": 1430.53,
          "high": 1432.22,
          "low": 1430.15,
          "close": 1430.53,
          "volume": 689,
          "delta": 165
        },
        {
          "time": 1796671200,
          "open": 1430.53,
          "high": 1431.49,
          "low": 1428.66,
          "close": 1430.53,
          "volume": 373,
          "delta": 89
        },
        {
          "time": 1796671260,
          "open": 1430.53,
          "high": 1433.36,
          "low": 1428.64,
          "close": 1432.53,
          "volume": 493,
          "delta": 119
        },
        {
          "time": 1796671320,
          "open": 1432.53,
          "high": 1436.64,
          "low": 1430.88,
          "close": 1435.08,
          "volume": 426,
          "delta": 102
        },
        {
          "time": 1796671380,
          "open": 1435.08,
          "high": 1436.47,
          "low": 1434.39,
          "close": 1435.13,
          "volume": 270,
          "delta": 64
        },
        {
          "time": 1796671440,
          "open": 1435.13,
          "high": 1441.12,
          "low": 1434.14,
          "close": 1438.96,
          "volume": 469,
          "delta": 113
        },
        {
          "time": 1796671500,
          "open": 1438.96,
          "high": 1441.91,
          "low": 1438.88,
          "close": 1440.29,
          "volume": 491,
          "delta": 117
        },
        {
          "time": 1796671560,
          "open": 1440.29,
          "high": 1444.76,
          "low": 1440.08,
          "close": 1442.73,
          "volume": 384,
          "delta": 92
        },
        {
          "time": 1796671620,
          "open": 1442.73,
          "high": 1446.7,
          "low": 1440.67,
          "close": 1445.09,
          "volume": 272,
          "delta": 66
        },
        {
          "time": 1796671680,
          "open": 1445.09,
          "high": 1447.29,
          "low": 1444.57,
          "close": 1447.29,
          "volume": 293,
          "delta": 71
        },
        {
          "time": 1796671740,
          "open": 1447.29,
          "high": 1449.92,
          "low": 1445.18,
          "close": 1448.41,
          "volume": 418,
          "delta": 100
        },
        {
          "time": 1796671800,
          "open": 1448.41,
          "high": 1448.53,
          "low": 1446.32,
          "close": 1448.4,
          "volume": 487,
          "delta": -117
        },
        {
          "time": 1796671860,
          "open": 1448.4,
          "high": 1453.03,
          "low": 1447.05,
          "close": 1452.29,
          "volume": 330,
          "delta": 80
        },
        {
          "time": 1796671920,
          "open": 1452.29,
          "high": 1453.99,
          "low": 1451.95,
          "close": 1453.63,
          "volume": 599,
          "delta": 143
        },
        {
          "time": 1796671980,
          "open": 1453.63,
          "high": 1456.62,
          "low": 1451.65,
          "close": 1454.91,
          "volume": 360,
          "delta": 86
        },
        {
          "time": 1796672040,
          "open": 1454.91,
          "high": 1456.08,
          "low": 1453.87,
          "close": 1456.02,
          "volume": 651,
          "delta": 157
        },
        {
          "time": 1796672100,
          "open": 1456.02,
          "high": 1458.37,
          "low": 1455.39,
          "close": 1457.51,
          "volume": 428,
          "delta": 102
        },
        {
          "time": 1796672160,
          "open": 1457.51,
          "high": 1457.13,
          "low": 1455.68,
          "close": 1455.86,
          "volume": 380,
          "delta": 8
        },
        {
          "time": 1796672220,
          "open": 1455.86,
          "high": 1456.19,
          "low": 1454.25,
          "close": 1456.19,
          "volume": 380,
          "delta": 180
        },
        {
          "time": 1796672280,
          "open": 1456.19,
          "high": 1457.94,
          "low": 1455.99,
          "close": 1457.33,
          "volume": 380,
          "delta": 42
        },
        {
          "time": 1796672340,
          "open": 1457.33,
          "high": 1458.44,
          "low": 1456.76,
          "close": 1457.43,
          "volume": 410,
          "delta": 108
        },
        {
          "time": 1796672400,
          "open": 1457.43,
          "high": 1457.5,
          "low": 1457.33,
          "close": 1457.33,
          "volume": 183,
          "delta": -126
        }
      ]
    },
    "NAS100": {
      "assetKey": "NAS100",
      "symbol": "NAS100",
      "category": "EQUITY_INDEX",
      "pipScale": 1,
      "spotPrice": 19835.96,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 50,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 85,
        "gueFitPct": 75.7,
        "poissonFitPct": 24.3,
        "spectralSpacingVariance": 0.419,
        "zeroCrossingRatePct": 46.6,
        "hurstPersistenceEst": 0.578,
        "regimeClassification": "TENDENCIA_COHERENTE",
        "summaryNote": "Espaciado tipo GUE con baja entropía y persistencia Hurst > 0.57: deriva direccional limpia."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 2104.8,
        "assetWinsOver5Usd": 2,
        "totalConsolidatedPips": 1153.8
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 20020.89,
          "high": 20024.24,
          "low": 20014.44,
          "close": 20017.06,
          "volume": 601,
          "delta": -121
        },
        {
          "time": 1796669820,
          "open": 20017.06,
          "high": 20020,
          "low": 20013.14,
          "close": 20015.55,
          "volume": 1234,
          "delta": -246
        },
        {
          "time": 1796669880,
          "open": 20015.55,
          "high": 20018.64,
          "low": 20007.33,
          "close": 20008.49,
          "volume": 790,
          "delta": -158
        },
        {
          "time": 1796669940,
          "open": 20008.49,
          "high": 20012.7,
          "low": 19994.18,
          "close": 19999.94,
          "volume": 896,
          "delta": -180
        },
        {
          "time": 1796670000,
          "open": 19999.94,
          "high": 20007.95,
          "low": 19996.51,
          "close": 20001.69,
          "volume": 908,
          "delta": 182
        },
        {
          "time": 1796670060,
          "open": 20001.69,
          "high": 20003.3,
          "low": 19997.09,
          "close": 20000.15,
          "volume": 884,
          "delta": -176
        },
        {
          "time": 1796670120,
          "open": 20000.15,
          "high": 20003.49,
          "low": 19996.51,
          "close": 19998.3,
          "volume": 1180,
          "delta": -236
        },
        {
          "time": 1796670180,
          "open": 19998.3,
          "high": 20001.46,
          "low": 19992.95,
          "close": 19996.13,
          "volume": 631,
          "delta": -127
        },
        {
          "time": 1796670240,
          "open": 19996.13,
          "high": 19998.74,
          "low": 19992.33,
          "close": 19992.68,
          "volume": 726,
          "delta": -146
        },
        {
          "time": 1796670300,
          "open": 19992.68,
          "high": 19996.85,
          "low": 19979.88,
          "close": 19984.4,
          "volume": 511,
          "delta": -103
        },
        {
          "time": 1796670360,
          "open": 19984.4,
          "high": 19990.13,
          "low": 19977.33,
          "close": 19981.1,
          "volume": 1140,
          "delta": -228
        },
        {
          "time": 1796670420,
          "open": 19981.1,
          "high": 19984.35,
          "low": 19972.22,
          "close": 19977.91,
          "volume": 709,
          "delta": -141
        },
        {
          "time": 1796670480,
          "open": 19977.91,
          "high": 19984.81,
          "low": 19975.52,
          "close": 19978.51,
          "volume": 1075,
          "delta": 215
        },
        {
          "time": 1796670540,
          "open": 19978.51,
          "high": 19980.9,
          "low": 19976.64,
          "close": 19979.06,
          "volume": 1183,
          "delta": 237
        },
        {
          "time": 1796670600,
          "open": 19979.06,
          "high": 19984.5,
          "low": 19968.02,
          "close": 19970.09,
          "volume": 947,
          "delta": -189
        },
        {
          "time": 1796670660,
          "open": 19970.09,
          "high": 19975.17,
          "low": 19964.03,
          "close": 19968.53,
          "volume": 1209,
          "delta": -241
        },
        {
          "time": 1796670720,
          "open": 19968.53,
          "high": 19972.56,
          "low": 19958.98,
          "close": 19961.91,
          "volume": 799,
          "delta": -159
        },
        {
          "time": 1796670780,
          "open": 19961.91,
          "high": 19962.58,
          "low": 19949.08,
          "close": 19952.79,
          "volume": 1144,
          "delta": -228
        },
        {
          "time": 1796670840,
          "open": 19952.79,
          "high": 19955.71,
          "low": 19948.02,
          "close": 19951.55,
          "volume": 548,
          "delta": -110
        },
        {
          "time": 1796670900,
          "open": 19951.55,
          "high": 19953.38,
          "low": 19942.36,
          "close": 19948.55,
          "volume": 963,
          "delta": -193
        },
        {
          "time": 1796670960,
          "open": 19948.55,
          "high": 19952.45,
          "low": 19946.56,
          "close": 19948.91,
          "volume": 779,
          "delta": 155
        },
        {
          "time": 1796671020,
          "open": 19948.91,
          "high": 19955.35,
          "low": 19938.99,
          "close": 19944.67,
          "volume": 1000,
          "delta": -200
        },
        {
          "time": 1796671080,
          "open": 19944.67,
          "high": 19950.24,
          "low": 19939.35,
          "close": 19942.88,
          "volume": 1157,
          "delta": -231
        },
        {
          "time": 1796671140,
          "open": 19942.88,
          "high": 19948.9,
          "low": 19931.93,
          "close": 19937.73,
          "volume": 1288,
          "delta": -258
        },
        {
          "time": 1796671200,
          "open": 19937.73,
          "high": 19942.4,
          "low": 19936.01,
          "close": 19936.47,
          "volume": 765,
          "delta": -153
        },
        {
          "time": 1796671260,
          "open": 19936.47,
          "high": 19942.46,
          "low": 19930.66,
          "close": 19931.54,
          "volume": 1258,
          "delta": -252
        },
        {
          "time": 1796671320,
          "open": 19931.54,
          "high": 19937.38,
          "low": 19928.25,
          "close": 19929.13,
          "volume": 517,
          "delta": -103
        },
        {
          "time": 1796671380,
          "open": 19929.13,
          "high": 19933.75,
          "low": 19924.12,
          "close": 19927.41,
          "volume": 635,
          "delta": -127
        },
        {
          "time": 1796671440,
          "open": 19927.41,
          "high": 19932.92,
          "low": 19919.09,
          "close": 19925.05,
          "volume": 1283,
          "delta": -257
        },
        {
          "time": 1796671500,
          "open": 19925.05,
          "high": 19927.39,
          "low": 19914.31,
          "close": 19919.18,
          "volume": 987,
          "delta": -197
        },
        {
          "time": 1796671560,
          "open": 19919.18,
          "high": 19920.12,
          "low": 19909.49,
          "close": 19913.13,
          "volume": 762,
          "delta": -152
        },
        {
          "time": 1796671620,
          "open": 19913.13,
          "high": 19918.57,
          "low": 19899.59,
          "close": 19905.25,
          "volume": 891,
          "delta": -179
        },
        {
          "time": 1796671680,
          "open": 19905.25,
          "high": 19910.54,
          "low": 19894.27,
          "close": 19894.62,
          "volume": 623,
          "delta": -125
        },
        {
          "time": 1796671740,
          "open": 19894.62,
          "high": 19895.36,
          "low": 19882.82,
          "close": 19888.6,
          "volume": 762,
          "delta": -152
        },
        {
          "time": 1796671800,
          "open": 19888.6,
          "high": 19889.33,
          "low": 19879.77,
          "close": 19885.32,
          "volume": 601,
          "delta": -121
        },
        {
          "time": 1796671860,
          "open": 19885.32,
          "high": 19887.5,
          "low": 19873.97,
          "close": 19878.51,
          "volume": 699,
          "delta": -139
        },
        {
          "time": 1796671920,
          "open": 19878.51,
          "high": 19880.58,
          "low": 19872.49,
          "close": 19874.4,
          "volume": 759,
          "delta": -151
        },
        {
          "time": 1796671980,
          "open": 19874.4,
          "high": 19878.29,
          "low": 19869.27,
          "close": 19870.51,
          "volume": 1098,
          "delta": -220
        },
        {
          "time": 1796672040,
          "open": 19870.51,
          "high": 19874.08,
          "low": 19862.03,
          "close": 19862.85,
          "volume": 1273,
          "delta": -255
        },
        {
          "time": 1796672100,
          "open": 19862.85,
          "high": 19865.79,
          "low": 19850.63,
          "close": 19855.84,
          "volume": 467,
          "delta": -93
        },
        {
          "time": 1796672160,
          "open": 19855.84,
          "high": 19857.83,
          "low": 19844.43,
          "close": 19847.74,
          "volume": 848,
          "delta": -170
        },
        {
          "time": 1796672220,
          "open": 19847.74,
          "high": 19849.85,
          "low": 19838.55,
          "close": 19844.52,
          "volume": 472,
          "delta": -94
        },
        {
          "time": 1796672280,
          "open": 19844.52,
          "high": 19845.57,
          "low": 19835.88,
          "close": 19840.44,
          "volume": 1044,
          "delta": -208
        },
        {
          "time": 1796672340,
          "open": 19840.44,
          "high": 19846.45,
          "low": 19831.08,
          "close": 19832.7,
          "volume": 954,
          "delta": -178
        },
        {
          "time": 1796672400,
          "open": 19832.7,
          "high": 19835.96,
          "low": 19830.84,
          "close": 19835.96,
          "volume": 305,
          "delta": -23
        }
      ]
    },
    "USOIL": {
      "assetKey": "USOIL",
      "symbol": "USOIL",
      "category": "COMMODITY",
      "pipScale": 0.01,
      "spotPrice": 84.55,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 46.8,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 77.4,
        "gueFitPct": 63.5,
        "poissonFitPct": 36.5,
        "spectralSpacingVariance": 0.551,
        "zeroCrossingRatePct": 44.3,
        "hurstPersistenceEst": 0.525,
        "regimeClassification": "OSCILACION_CRITICA",
        "summaryNote": "Oscilación estructurada cerca de banda crítica; requiere confirmación por ruptura de condición."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 1273,
        "assetWinsOver5Usd": 2,
        "totalConsolidatedPips": 48
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 83.28,
          "high": 83.33,
          "low": 83.24,
          "close": 83.31,
          "volume": 1010,
          "delta": 162
        },
        {
          "time": 1796669820,
          "open": 83.31,
          "high": 83.38,
          "low": 83.3,
          "close": 83.35,
          "volume": 813,
          "delta": 131
        },
        {
          "time": 1796669880,
          "open": 83.35,
          "high": 83.37,
          "low": 83.32,
          "close": 83.36,
          "volume": 485,
          "delta": 77
        },
        {
          "time": 1796669940,
          "open": 83.36,
          "high": 83.38,
          "low": 83.35,
          "close": 83.37,
          "volume": 431,
          "delta": 69
        },
        {
          "time": 1796670000,
          "open": 83.37,
          "high": 83.41,
          "low": 83.35,
          "close": 83.38,
          "volume": 944,
          "delta": 152
        },
        {
          "time": 1796670060,
          "open": 83.38,
          "high": 83.41,
          "low": 83.36,
          "close": 83.4,
          "volume": 569,
          "delta": 91
        },
        {
          "time": 1796670120,
          "open": 83.4,
          "high": 83.46,
          "low": 83.39,
          "close": 83.42,
          "volume": 413,
          "delta": 67
        },
        {
          "time": 1796670180,
          "open": 83.42,
          "high": 83.5,
          "low": 83.39,
          "close": 83.47,
          "volume": 382,
          "delta": 62
        },
        {
          "time": 1796670240,
          "open": 83.47,
          "high": 83.54,
          "low": 83.45,
          "close": 83.51,
          "volume": 471,
          "delta": 75
        },
        {
          "time": 1796670300,
          "open": 83.51,
          "high": 83.54,
          "low": 83.47,
          "close": 83.53,
          "volume": 916,
          "delta": 146
        },
        {
          "time": 1796670360,
          "open": 83.53,
          "high": 83.61,
          "low": 83.5,
          "close": 83.58,
          "volume": 943,
          "delta": 151
        },
        {
          "time": 1796670420,
          "open": 83.58,
          "high": 83.6,
          "low": 83.56,
          "close": 83.59,
          "volume": 396,
          "delta": 64
        },
        {
          "time": 1796670480,
          "open": 83.59,
          "high": 83.64,
          "low": 83.57,
          "close": 83.63,
          "volume": 1019,
          "delta": 163
        },
        {
          "time": 1796670540,
          "open": 83.63,
          "high": 83.71,
          "low": 83.6,
          "close": 83.68,
          "volume": 658,
          "delta": 106
        },
        {
          "time": 1796670600,
          "open": 83.68,
          "high": 83.74,
          "low": 83.64,
          "close": 83.71,
          "volume": 369,
          "delta": 59
        },
        {
          "time": 1796670660,
          "open": 83.71,
          "high": 83.76,
          "low": 83.71,
          "close": 83.75,
          "volume": 620,
          "delta": 100
        },
        {
          "time": 1796670720,
          "open": 83.75,
          "high": 83.8,
          "low": 83.72,
          "close": 83.77,
          "volume": 643,
          "delta": 103
        },
        {
          "time": 1796670780,
          "open": 83.77,
          "high": 83.84,
          "low": 83.73,
          "close": 83.81,
          "volume": 475,
          "delta": 77
        },
        {
          "time": 1796670840,
          "open": 83.81,
          "high": 83.86,
          "low": 83.8,
          "close": 83.83,
          "volume": 583,
          "delta": 93
        },
        {
          "time": 1796670900,
          "open": 83.83,
          "high": 83.84,
          "low": 83.79,
          "close": 83.83,
          "volume": 429,
          "delta": 69
        },
        {
          "time": 1796670960,
          "open": 83.83,
          "high": 83.9,
          "low": 83.82,
          "close": 83.88,
          "volume": 535,
          "delta": 85
        },
        {
          "time": 1796671020,
          "open": 83.88,
          "high": 83.93,
          "low": 83.85,
          "close": 83.9,
          "volume": 807,
          "delta": 129
        },
        {
          "time": 1796671080,
          "open": 83.9,
          "high": 83.96,
          "low": 83.89,
          "close": 83.92,
          "volume": 950,
          "delta": 152
        },
        {
          "time": 1796671140,
          "open": 83.92,
          "high": 83.96,
          "low": 83.88,
          "close": 83.94,
          "volume": 495,
          "delta": 79
        },
        {
          "time": 1796671200,
          "open": 83.94,
          "high": 83.98,
          "low": 83.92,
          "close": 83.98,
          "volume": 714,
          "delta": 114
        },
        {
          "time": 1796671260,
          "open": 83.98,
          "high": 84.08,
          "low": 83.96,
          "close": 84.04,
          "volume": 467,
          "delta": 75
        },
        {
          "time": 1796671320,
          "open": 84.04,
          "high": 84.07,
          "low": 84.02,
          "close": 84.06,
          "volume": 603,
          "delta": 97
        },
        {
          "time": 1796671380,
          "open": 84.06,
          "high": 84.08,
          "low": 84.04,
          "close": 84.08,
          "volume": 549,
          "delta": 87
        },
        {
          "time": 1796671440,
          "open": 84.08,
          "high": 84.18,
          "low": 84.06,
          "close": 84.14,
          "volume": 745,
          "delta": 119
        },
        {
          "time": 1796671500,
          "open": 84.14,
          "high": 84.19,
          "low": 84.12,
          "close": 84.18,
          "volume": 380,
          "delta": 60
        },
        {
          "time": 1796671560,
          "open": 84.18,
          "high": 84.22,
          "low": 84.18,
          "close": 84.21,
          "volume": 828,
          "delta": 132
        },
        {
          "time": 1796671620,
          "open": 84.21,
          "high": 84.26,
          "low": 84.18,
          "close": 84.24,
          "volume": 570,
          "delta": 92
        },
        {
          "time": 1796671680,
          "open": 84.24,
          "high": 84.32,
          "low": 84.21,
          "close": 84.29,
          "volume": 515,
          "delta": 83
        },
        {
          "time": 1796671740,
          "open": 84.29,
          "high": 84.32,
          "low": 84.29,
          "close": 84.3,
          "volume": 985,
          "delta": 157
        },
        {
          "time": 1796671800,
          "open": 84.3,
          "high": 84.38,
          "low": 84.26,
          "close": 84.36,
          "volume": 827,
          "delta": 133
        },
        {
          "time": 1796671860,
          "open": 84.36,
          "high": 84.43,
          "low": 84.34,
          "close": 84.4,
          "volume": 900,
          "delta": 144
        },
        {
          "time": 1796671920,
          "open": 84.4,
          "high": 84.44,
          "low": 84.37,
          "close": 84.41,
          "volume": 934,
          "delta": 150
        },
        {
          "time": 1796671980,
          "open": 84.41,
          "high": 84.48,
          "low": 84.39,
          "close": 84.44,
          "volume": 726,
          "delta": 116
        },
        {
          "time": 1796672040,
          "open": 84.44,
          "high": 84.5,
          "low": 84.4,
          "close": 84.49,
          "volume": 490,
          "delta": 78
        },
        {
          "time": 1796672100,
          "open": 84.49,
          "high": 84.56,
          "low": 84.45,
          "close": 84.53,
          "volume": 552,
          "delta": 88
        },
        {
          "time": 1796672160,
          "open": 84.53,
          "high": 84.56,
          "low": 84.49,
          "close": 84.55,
          "volume": 802,
          "delta": 128
        },
        {
          "time": 1796672220,
          "open": 84.55,
          "high": 84.58,
          "low": 84.54,
          "close": 84.56,
          "volume": 567,
          "delta": 91
        },
        {
          "time": 1796672280,
          "open": 84.56,
          "high": 84.61,
          "low": 84.56,
          "close": 84.59,
          "volume": 774,
          "delta": 124
        },
        {
          "time": 1796672340,
          "open": 84.59,
          "high": 84.65,
          "low": 84.55,
          "close": 84.61,
          "volume": 498,
          "delta": 12
        },
        {
          "time": 1796672400,
          "open": 84.61,
          "high": 84.61,
          "low": 84.55,
          "close": 84.55,
          "volume": 223,
          "delta": -41
        }
      ]
    },
    "EURUSD": {
      "assetKey": "EURUSD",
      "symbol": "EUR/USD",
      "category": "FOREX_MAJOR",
      "pipScale": 0.0001,
      "spotPrice": 1.09786,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 49.2,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 81.7,
        "gueFitPct": 76.8,
        "poissonFitPct": 23.2,
        "spectralSpacingVariance": 0.407,
        "zeroCrossingRatePct": 52.3,
        "hurstPersistenceEst": 0.544,
        "regimeClassification": "OSCILACION_CRITICA",
        "summaryNote": "Oscilación estructurada cerca de banda crítica; requiere confirmación por ruptura de condición."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 62.7,
        "assetWinsOver5Usd": 0,
        "totalConsolidatedPips": 0
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 1.09449,
          "high": 1.09461,
          "low": 1.09439,
          "close": 1.0945,
          "volume": 849,
          "delta": 119
        },
        {
          "time": 1796669820,
          "open": 1.0945,
          "high": 1.09466,
          "low": 1.09445,
          "close": 1.09455,
          "volume": 941,
          "delta": 131
        },
        {
          "time": 1796669880,
          "open": 1.09455,
          "high": 1.09465,
          "low": 1.09449,
          "close": 1.0946,
          "volume": 1431,
          "delta": 201
        },
        {
          "time": 1796669940,
          "open": 1.0946,
          "high": 1.09472,
          "low": 1.09458,
          "close": 1.09471,
          "volume": 1400,
          "delta": 196
        },
        {
          "time": 1796670000,
          "open": 1.09471,
          "high": 1.09486,
          "low": 1.09466,
          "close": 1.09481,
          "volume": 1280,
          "delta": 180
        },
        {
          "time": 1796670060,
          "open": 1.09481,
          "high": 1.09494,
          "low": 1.09478,
          "close": 1.09486,
          "volume": 841,
          "delta": 117
        },
        {
          "time": 1796670120,
          "open": 1.09486,
          "high": 1.09505,
          "low": 1.09478,
          "close": 1.09496,
          "volume": 1072,
          "delta": 150
        },
        {
          "time": 1796670180,
          "open": 1.09496,
          "high": 1.09512,
          "low": 1.09486,
          "close": 1.09507,
          "volume": 819,
          "delta": 115
        },
        {
          "time": 1796670240,
          "open": 1.09507,
          "high": 1.09519,
          "low": 1.09502,
          "close": 1.0951,
          "volume": 1216,
          "delta": 170
        },
        {
          "time": 1796670300,
          "open": 1.0951,
          "high": 1.09528,
          "low": 1.095,
          "close": 1.09524,
          "volume": 1693,
          "delta": 237
        },
        {
          "time": 1796670360,
          "open": 1.09524,
          "high": 1.09546,
          "low": 1.09518,
          "close": 1.0954,
          "volume": 1748,
          "delta": 244
        },
        {
          "time": 1796670420,
          "open": 1.0954,
          "high": 1.09561,
          "low": 1.09539,
          "close": 1.09553,
          "volume": 1473,
          "delta": 207
        },
        {
          "time": 1796670480,
          "open": 1.09553,
          "high": 1.09571,
          "low": 1.09547,
          "close": 1.0957,
          "volume": 809,
          "delta": 113
        },
        {
          "time": 1796670540,
          "open": 1.0957,
          "high": 1.09578,
          "low": 1.09564,
          "close": 1.09571,
          "volume": 753,
          "delta": 105
        },
        {
          "time": 1796670600,
          "open": 1.09571,
          "high": 1.09583,
          "low": 1.09568,
          "close": 1.09573,
          "volume": 1175,
          "delta": 165
        },
        {
          "time": 1796670660,
          "open": 1.09573,
          "high": 1.09585,
          "low": 1.09571,
          "close": 1.09581,
          "volume": 613,
          "delta": 85
        },
        {
          "time": 1796670720,
          "open": 1.09581,
          "high": 1.09597,
          "low": 1.09577,
          "close": 1.09593,
          "volume": 1501,
          "delta": 211
        },
        {
          "time": 1796670780,
          "open": 1.09593,
          "high": 1.09615,
          "low": 1.09587,
          "close": 1.09608,
          "volume": 655,
          "delta": 91
        },
        {
          "time": 1796670840,
          "open": 1.09608,
          "high": 1.09621,
          "low": 1.09599,
          "close": 1.09616,
          "volume": 1114,
          "delta": 156
        },
        {
          "time": 1796670900,
          "open": 1.09616,
          "high": 1.09626,
          "low": 1.09609,
          "close": 1.09624,
          "volume": 1479,
          "delta": 207
        },
        {
          "time": 1796670960,
          "open": 1.09624,
          "high": 1.09631,
          "low": 1.09619,
          "close": 1.09628,
          "volume": 827,
          "delta": 115
        },
        {
          "time": 1796671020,
          "open": 1.09628,
          "high": 1.09651,
          "low": 1.09618,
          "close": 1.09641,
          "volume": 1264,
          "delta": 176
        },
        {
          "time": 1796671080,
          "open": 1.09641,
          "high": 1.09657,
          "low": 1.09641,
          "close": 1.09647,
          "volume": 1101,
          "delta": 155
        },
        {
          "time": 1796671140,
          "open": 1.09647,
          "high": 1.09669,
          "low": 1.09644,
          "close": 1.09662,
          "volume": 1260,
          "delta": 176
        },
        {
          "time": 1796671200,
          "open": 1.09662,
          "high": 1.09682,
          "low": 1.09654,
          "close": 1.0967,
          "volume": 1428,
          "delta": 200
        },
        {
          "time": 1796671260,
          "open": 1.0967,
          "high": 1.09689,
          "low": 1.09664,
          "close": 1.0968,
          "volume": 1701,
          "delta": 239
        },
        {
          "time": 1796671320,
          "open": 1.0968,
          "high": 1.09696,
          "low": 1.0968,
          "close": 1.09686,
          "volume": 613,
          "delta": 85
        },
        {
          "time": 1796671380,
          "open": 1.09686,
          "high": 1.09696,
          "low": 1.09681,
          "close": 1.09693,
          "volume": 690,
          "delta": 96
        },
        {
          "time": 1796671440,
          "open": 1.09693,
          "high": 1.09713,
          "low": 1.09683,
          "close": 1.09703,
          "volume": 1008,
          "delta": 142
        },
        {
          "time": 1796671500,
          "open": 1.09703,
          "high": 1.09706,
          "low": 1.09694,
          "close": 1.09704,
          "volume": 1154,
          "delta": 162
        },
        {
          "time": 1796671560,
          "open": 1.09704,
          "high": 1.09729,
          "low": 1.09696,
          "close": 1.0972,
          "volume": 1658,
          "delta": 232
        },
        {
          "time": 1796671620,
          "open": 1.0972,
          "high": 1.09732,
          "low": 1.09713,
          "close": 1.09731,
          "volume": 1135,
          "delta": 159
        },
        {
          "time": 1796671680,
          "open": 1.09731,
          "high": 1.09742,
          "low": 1.09728,
          "close": 1.0973,
          "volume": 661,
          "delta": -93
        },
        {
          "time": 1796671740,
          "open": 1.0973,
          "high": 1.09736,
          "low": 1.09728,
          "close": 1.09732,
          "volume": 1061,
          "delta": 149
        },
        {
          "time": 1796671800,
          "open": 1.09732,
          "high": 1.09744,
          "low": 1.09727,
          "close": 1.09738,
          "volume": 1289,
          "delta": 181
        },
        {
          "time": 1796671860,
          "open": 1.09738,
          "high": 1.09763,
          "low": 1.09738,
          "close": 1.09752,
          "volume": 1406,
          "delta": 196
        },
        {
          "time": 1796671920,
          "open": 1.09752,
          "high": 1.09767,
          "low": 1.0975,
          "close": 1.09766,
          "volume": 1164,
          "delta": 162
        },
        {
          "time": 1796671980,
          "open": 1.09766,
          "high": 1.09775,
          "low": 1.09755,
          "close": 1.09769,
          "volume": 1795,
          "delta": 251
        },
        {
          "time": 1796672040,
          "open": 1.09769,
          "high": 1.09797,
          "low": 1.09762,
          "close": 1.09787,
          "volume": 1345,
          "delta": 189
        },
        {
          "time": 1796672100,
          "open": 1.09787,
          "high": 1.098,
          "low": 1.09784,
          "close": 1.09798,
          "volume": 1111,
          "delta": 155
        },
        {
          "time": 1796672160,
          "open": 1.09798,
          "high": 1.09811,
          "low": 1.09798,
          "close": 1.09809,
          "volume": 1587,
          "delta": 223
        },
        {
          "time": 1796672220,
          "open": 1.09809,
          "high": 1.0981,
          "low": 1.09797,
          "close": 1.09798,
          "volume": 296,
          "delta": 44
        },
        {
          "time": 1796672280,
          "open": 1.09798,
          "high": 1.09798,
          "low": 1.09793,
          "close": 1.09797,
          "volume": 94,
          "delta": 114
        },
        {
          "time": 1796672340,
          "open": 1.09797,
          "high": 1.09801,
          "low": 1.09779,
          "close": 1.09783,
          "volume": 523,
          "delta": -91
        },
        {
          "time": 1796672400,
          "open": 1.09783,
          "high": 1.09786,
          "low": 1.09783,
          "close": 1.09786,
          "volume": 280,
          "delta": 78
        }
      ]
    },
    "GBPUSD": {
      "assetKey": "GBPUSD",
      "symbol": "GBP/USD",
      "category": "FOREX_MAJOR",
      "pipScale": 0.0001,
      "spotPrice": 1.31971,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 53,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 83.4,
        "gueFitPct": 73.7,
        "poissonFitPct": 26.3,
        "spectralSpacingVariance": 0.441,
        "zeroCrossingRatePct": 44.3,
        "hurstPersistenceEst": 0.575,
        "regimeClassification": "TENDENCIA_COHERENTE",
        "summaryNote": "Espaciado tipo GUE con baja entropía y persistencia Hurst > 0.57: deriva direccional limpia."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 132.2,
        "assetWinsOver5Usd": 1,
        "totalConsolidatedPips": 101.6
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 1.31617,
          "high": 1.31633,
          "low": 1.31614,
          "close": 1.31629,
          "volume": 1555,
          "delta": 217
        },
        {
          "time": 1796669820,
          "open": 1.31629,
          "high": 1.31631,
          "low": 1.31625,
          "close": 1.31629,
          "volume": 1526,
          "delta": 214
        },
        {
          "time": 1796669880,
          "open": 1.31629,
          "high": 1.31648,
          "low": 1.31617,
          "close": 1.3164,
          "volume": 1325,
          "delta": 185
        },
        {
          "time": 1796669940,
          "open": 1.3164,
          "high": 1.31664,
          "low": 1.31639,
          "close": 1.31653,
          "volume": 1097,
          "delta": 153
        },
        {
          "time": 1796670000,
          "open": 1.31653,
          "high": 1.31672,
          "low": 1.31645,
          "close": 1.31661,
          "volume": 1510,
          "delta": 212
        },
        {
          "time": 1796670060,
          "open": 1.31661,
          "high": 1.31681,
          "low": 1.31656,
          "close": 1.31674,
          "volume": 1181,
          "delta": 165
        },
        {
          "time": 1796670120,
          "open": 1.31674,
          "high": 1.31687,
          "low": 1.31667,
          "close": 1.31682,
          "volume": 1571,
          "delta": 219
        },
        {
          "time": 1796670180,
          "open": 1.31682,
          "high": 1.31702,
          "low": 1.31678,
          "close": 1.31696,
          "volume": 1525,
          "delta": 213
        },
        {
          "time": 1796670240,
          "open": 1.31696,
          "high": 1.31718,
          "low": 1.31692,
          "close": 1.31708,
          "volume": 1671,
          "delta": 233
        },
        {
          "time": 1796670300,
          "open": 1.31708,
          "high": 1.31725,
          "low": 1.31704,
          "close": 1.31715,
          "volume": 764,
          "delta": 106
        },
        {
          "time": 1796670360,
          "open": 1.31715,
          "high": 1.31725,
          "low": 1.31714,
          "close": 1.31721,
          "volume": 1750,
          "delta": 244
        },
        {
          "time": 1796670420,
          "open": 1.31721,
          "high": 1.31735,
          "low": 1.31717,
          "close": 1.31729,
          "volume": 1733,
          "delta": 243
        },
        {
          "time": 1796670480,
          "open": 1.31729,
          "high": 1.31741,
          "low": 1.31719,
          "close": 1.31732,
          "volume": 704,
          "delta": 98
        },
        {
          "time": 1796670540,
          "open": 1.31732,
          "high": 1.31758,
          "low": 1.31732,
          "close": 1.31749,
          "volume": 760,
          "delta": 106
        },
        {
          "time": 1796670600,
          "open": 1.31749,
          "high": 1.31771,
          "low": 1.31742,
          "close": 1.31763,
          "volume": 1547,
          "delta": 217
        },
        {
          "time": 1796670660,
          "open": 1.31763,
          "high": 1.31769,
          "low": 1.31759,
          "close": 1.31765,
          "volume": 846,
          "delta": 118
        },
        {
          "time": 1796670720,
          "open": 1.31765,
          "high": 1.3179,
          "low": 1.31759,
          "close": 1.3178,
          "volume": 786,
          "delta": 110
        },
        {
          "time": 1796670780,
          "open": 1.3178,
          "high": 1.31789,
          "low": 1.31779,
          "close": 1.3178,
          "volume": 1337,
          "delta": 187
        },
        {
          "time": 1796670840,
          "open": 1.3178,
          "high": 1.31791,
          "low": 1.31773,
          "close": 1.31782,
          "volume": 651,
          "delta": 91
        },
        {
          "time": 1796670900,
          "open": 1.31782,
          "high": 1.31796,
          "low": 1.31772,
          "close": 1.31785,
          "volume": 620,
          "delta": 86
        },
        {
          "time": 1796670960,
          "open": 1.31785,
          "high": 1.31793,
          "low": 1.3178,
          "close": 1.31791,
          "volume": 841,
          "delta": 117
        },
        {
          "time": 1796671020,
          "open": 1.31791,
          "high": 1.3181,
          "low": 1.31779,
          "close": 1.31801,
          "volume": 1042,
          "delta": 146
        },
        {
          "time": 1796671080,
          "open": 1.31801,
          "high": 1.31813,
          "low": 1.31792,
          "close": 1.3181,
          "volume": 1395,
          "delta": 195
        },
        {
          "time": 1796671140,
          "open": 1.3181,
          "high": 1.31819,
          "low": 1.31803,
          "close": 1.31819,
          "volume": 1722,
          "delta": 242
        },
        {
          "time": 1796671200,
          "open": 1.31819,
          "high": 1.31829,
          "low": 1.31819,
          "close": 1.31825,
          "volume": 739,
          "delta": 103
        },
        {
          "time": 1796671260,
          "open": 1.31825,
          "high": 1.31847,
          "low": 1.31824,
          "close": 1.31843,
          "volume": 690,
          "delta": 96
        },
        {
          "time": 1796671320,
          "open": 1.31843,
          "high": 1.31861,
          "low": 1.31835,
          "close": 1.31856,
          "volume": 861,
          "delta": 121
        },
        {
          "time": 1796671380,
          "open": 1.31856,
          "high": 1.31877,
          "low": 1.31853,
          "close": 1.31868,
          "volume": 1101,
          "delta": 155
        },
        {
          "time": 1796671440,
          "open": 1.31868,
          "high": 1.31878,
          "low": 1.31865,
          "close": 1.31873,
          "volume": 1213,
          "delta": 169
        },
        {
          "time": 1796671500,
          "open": 1.31873,
          "high": 1.31889,
          "low": 1.31867,
          "close": 1.31877,
          "volume": 762,
          "delta": 106
        },
        {
          "time": 1796671560,
          "open": 1.31877,
          "high": 1.31898,
          "low": 1.31876,
          "close": 1.31889,
          "volume": 1328,
          "delta": 186
        },
        {
          "time": 1796671620,
          "open": 1.31889,
          "high": 1.3192,
          "low": 1.31886,
          "close": 1.31908,
          "volume": 632,
          "delta": 88
        },
        {
          "time": 1796671680,
          "open": 1.31908,
          "high": 1.31923,
          "low": 1.31903,
          "close": 1.31914,
          "volume": 854,
          "delta": 120
        },
        {
          "time": 1796671740,
          "open": 1.31914,
          "high": 1.31928,
          "low": 1.31914,
          "close": 1.31919,
          "volume": 1392,
          "delta": 194
        },
        {
          "time": 1796671800,
          "open": 1.31919,
          "high": 1.31927,
          "low": 1.3191,
          "close": 1.31927,
          "volume": 1528,
          "delta": 214
        },
        {
          "time": 1796671860,
          "open": 1.31927,
          "high": 1.31934,
          "low": 1.31923,
          "close": 1.31931,
          "volume": 1641,
          "delta": 229
        },
        {
          "time": 1796671920,
          "open": 1.31931,
          "high": 1.31954,
          "low": 1.31928,
          "close": 1.31945,
          "volume": 1356,
          "delta": 190
        },
        {
          "time": 1796671980,
          "open": 1.31945,
          "high": 1.31957,
          "low": 1.3194,
          "close": 1.31951,
          "volume": 919,
          "delta": 129
        },
        {
          "time": 1796672040,
          "open": 1.31951,
          "high": 1.3196,
          "low": 1.31946,
          "close": 1.31954,
          "volume": 798,
          "delta": 112
        },
        {
          "time": 1796672100,
          "open": 1.31954,
          "high": 1.31964,
          "low": 1.31946,
          "close": 1.31957,
          "volume": 1054,
          "delta": 148
        },
        {
          "time": 1796672160,
          "open": 1.31957,
          "high": 1.31981,
          "low": 1.31948,
          "close": 1.31972,
          "volume": 879,
          "delta": 123
        },
        {
          "time": 1796672220,
          "open": 1.31972,
          "high": 1.31972,
          "low": 1.31959,
          "close": 1.31966,
          "volume": 368,
          "delta": 6
        },
        {
          "time": 1796672280,
          "open": 1.31966,
          "high": 1.31967,
          "low": 1.31963,
          "close": 1.31965,
          "volume": 129,
          "delta": 29
        },
        {
          "time": 1796672340,
          "open": 1.31965,
          "high": 1.31975,
          "low": 1.31961,
          "close": 1.31967,
          "volume": 552,
          "delta": 146
        },
        {
          "time": 1796672400,
          "open": 1.31967,
          "high": 1.31971,
          "low": 1.31967,
          "close": 1.3197,
          "volume": 225,
          "delta": -3
        }
      ]
    },
    "USDJPY": {
      "assetKey": "USDJPY",
      "symbol": "USD/JPY",
      "category": "FOREX_MAJOR",
      "pipScale": 0.01,
      "spotPrice": 153.575,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 53.7,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 78.3,
        "gueFitPct": 73.4,
        "poissonFitPct": 26.6,
        "spectralSpacingVariance": 0.444,
        "zeroCrossingRatePct": 53.4,
        "hurstPersistenceEst": 0.497,
        "regimeClassification": "OSCILACION_CRITICA",
        "summaryNote": "Oscilación estructurada cerca de banda crítica; requiere confirmación por ruptura de condición."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 129.2,
        "assetWinsOver5Usd": 0,
        "totalConsolidatedPips": 0
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 153.207,
          "high": 153.23,
          "low": 153.207,
          "close": 153.221,
          "volume": 1584,
          "delta": 222
        },
        {
          "time": 1796669820,
          "open": 153.221,
          "high": 153.23,
          "low": 153.219,
          "close": 153.224,
          "volume": 834,
          "delta": 116
        },
        {
          "time": 1796669880,
          "open": 153.224,
          "high": 153.242,
          "low": 153.214,
          "close": 153.233,
          "volume": 1123,
          "delta": 157
        },
        {
          "time": 1796669940,
          "open": 153.233,
          "high": 153.252,
          "low": 153.228,
          "close": 153.241,
          "volume": 1197,
          "delta": 167
        },
        {
          "time": 1796670000,
          "open": 153.241,
          "high": 153.25,
          "low": 153.237,
          "close": 153.246,
          "volume": 1236,
          "delta": 174
        },
        {
          "time": 1796670060,
          "open": 153.246,
          "high": 153.258,
          "low": 153.243,
          "close": 153.255,
          "volume": 1448,
          "delta": 202
        },
        {
          "time": 1796670120,
          "open": 153.255,
          "high": 153.261,
          "low": 153.243,
          "close": 153.26,
          "volume": 812,
          "delta": 114
        },
        {
          "time": 1796670180,
          "open": 153.26,
          "high": 153.275,
          "low": 153.256,
          "close": 153.267,
          "volume": 618,
          "delta": 86
        },
        {
          "time": 1796670240,
          "open": 153.267,
          "high": 153.275,
          "low": 153.255,
          "close": 153.27,
          "volume": 1330,
          "delta": 186
        },
        {
          "time": 1796670300,
          "open": 153.27,
          "high": 153.283,
          "low": 153.265,
          "close": 153.279,
          "volume": 985,
          "delta": 137
        },
        {
          "time": 1796670360,
          "open": 153.279,
          "high": 153.286,
          "low": 153.27,
          "close": 153.282,
          "volume": 1668,
          "delta": 234
        },
        {
          "time": 1796670420,
          "open": 153.282,
          "high": 153.3,
          "low": 153.272,
          "close": 153.289,
          "volume": 955,
          "delta": 133
        },
        {
          "time": 1796670480,
          "open": 153.289,
          "high": 153.296,
          "low": 153.287,
          "close": 153.29,
          "volume": 932,
          "delta": 130
        },
        {
          "time": 1796670540,
          "open": 153.29,
          "high": 153.306,
          "low": 153.286,
          "close": 153.295,
          "volume": 1734,
          "delta": 242
        },
        {
          "time": 1796670600,
          "open": 153.295,
          "high": 153.318,
          "low": 153.288,
          "close": 153.306,
          "volume": 878,
          "delta": 122
        },
        {
          "time": 1796670660,
          "open": 153.306,
          "high": 153.327,
          "low": 153.301,
          "close": 153.322,
          "volume": 1035,
          "delta": 145
        },
        {
          "time": 1796670720,
          "open": 153.322,
          "high": 153.33,
          "low": 153.32,
          "close": 153.329,
          "volume": 923,
          "delta": 129
        },
        {
          "time": 1796670780,
          "open": 153.329,
          "high": 153.344,
          "low": 153.324,
          "close": 153.336,
          "volume": 645,
          "delta": 91
        },
        {
          "time": 1796670840,
          "open": 153.336,
          "high": 153.358,
          "low": 153.332,
          "close": 153.35,
          "volume": 1614,
          "delta": 226
        },
        {
          "time": 1796670900,
          "open": 153.35,
          "high": 153.369,
          "low": 153.343,
          "close": 153.36,
          "volume": 695,
          "delta": 97
        },
        {
          "time": 1796670960,
          "open": 153.36,
          "high": 153.37,
          "low": 153.359,
          "close": 153.367,
          "volume": 1298,
          "delta": 182
        },
        {
          "time": 1796671020,
          "open": 153.367,
          "high": 153.375,
          "low": 153.358,
          "close": 153.374,
          "volume": 1302,
          "delta": 182
        },
        {
          "time": 1796671080,
          "open": 153.374,
          "high": 153.385,
          "low": 153.374,
          "close": 153.378,
          "volume": 1178,
          "delta": 164
        },
        {
          "time": 1796671140,
          "open": 153.378,
          "high": 153.403,
          "low": 153.372,
          "close": 153.391,
          "volume": 1252,
          "delta": 176
        },
        {
          "time": 1796671200,
          "open": 153.391,
          "high": 153.41,
          "low": 153.383,
          "close": 153.399,
          "volume": 1108,
          "delta": 156
        },
        {
          "time": 1796671260,
          "open": 153.399,
          "high": 153.409,
          "low": 153.396,
          "close": 153.404,
          "volume": 1606,
          "delta": 224
        },
        {
          "time": 1796671320,
          "open": 153.404,
          "high": 153.418,
          "low": 153.395,
          "close": 153.409,
          "volume": 761,
          "delta": 107
        },
        {
          "time": 1796671380,
          "open": 153.409,
          "high": 153.416,
          "low": 153.398,
          "close": 153.415,
          "volume": 1036,
          "delta": 146
        },
        {
          "time": 1796671440,
          "open": 153.415,
          "high": 153.428,
          "low": 153.406,
          "close": 153.42,
          "volume": 935,
          "delta": 131
        },
        {
          "time": 1796671500,
          "open": 153.42,
          "high": 153.435,
          "low": 153.409,
          "close": 153.429,
          "volume": 1048,
          "delta": 146
        },
        {
          "time": 1796671560,
          "open": 153.429,
          "high": 153.444,
          "low": 153.428,
          "close": 153.437,
          "volume": 1166,
          "delta": 164
        },
        {
          "time": 1796671620,
          "open": 153.437,
          "high": 153.451,
          "low": 153.432,
          "close": 153.45,
          "volume": 1087,
          "delta": 153
        },
        {
          "time": 1796671680,
          "open": 153.45,
          "high": 153.461,
          "low": 153.441,
          "close": 153.454,
          "volume": 659,
          "delta": 93
        },
        {
          "time": 1796671740,
          "open": 153.454,
          "high": 153.48,
          "low": 153.448,
          "close": 153.473,
          "volume": 1700,
          "delta": 238
        },
        {
          "time": 1796671800,
          "open": 153.473,
          "high": 153.486,
          "low": 153.472,
          "close": 153.479,
          "volume": 946,
          "delta": 132
        },
        {
          "time": 1796671860,
          "open": 153.479,
          "high": 153.484,
          "low": 153.474,
          "close": 153.482,
          "volume": 1189,
          "delta": 167
        },
        {
          "time": 1796671920,
          "open": 153.482,
          "high": 153.494,
          "low": 153.471,
          "close": 153.491,
          "volume": 991,
          "delta": 139
        },
        {
          "time": 1796671980,
          "open": 153.491,
          "high": 153.5,
          "low": 153.488,
          "close": 153.495,
          "volume": 1337,
          "delta": 187
        },
        {
          "time": 1796672040,
          "open": 153.495,
          "high": 153.524,
          "low": 153.492,
          "close": 153.514,
          "volume": 1309,
          "delta": 183
        },
        {
          "time": 1796672100,
          "open": 153.514,
          "high": 153.528,
          "low": 153.505,
          "close": 153.521,
          "volume": 1510,
          "delta": 212
        },
        {
          "time": 1796672160,
          "open": 153.521,
          "high": 153.539,
          "low": 153.514,
          "close": 153.528,
          "volume": 1461,
          "delta": 205
        },
        {
          "time": 1796672220,
          "open": 153.528,
          "high": 153.546,
          "low": 153.528,
          "close": 153.543,
          "volume": 298,
          "delta": 58
        },
        {
          "time": 1796672280,
          "open": 153.543,
          "high": 153.567,
          "low": 153.543,
          "close": 153.565,
          "volume": 144,
          "delta": 107
        },
        {
          "time": 1796672340,
          "open": 153.565,
          "high": 153.578,
          "low": 153.563,
          "close": 153.576,
          "volume": 506,
          "delta": -26
        },
        {
          "time": 1796672400,
          "open": 153.576,
          "high": 153.577,
          "low": 153.575,
          "close": 153.575,
          "volume": 244,
          "delta": 30
        }
      ]
    },
    "USDCHF": {
      "assetKey": "USDCHF",
      "symbol": "USD/CHF",
      "category": "FOREX_MAJOR",
      "pipScale": 0.0001,
      "spotPrice": 0.9102,
      "verdict": "LATERAL_NEUTRA",
      "confidencePct": 53.5,
      "displacementPips": 0,
      "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
      },
      "thresholds": {
        "minHybridScorePct": 50,
        "maxAbsorptionRisk": 82,
        "minGaussZScore": 0.65,
        "minVolumeImpulsePct": 24,
        "maxDelayPips": 5,
        "minTargetUsdAt01Lot": 5
      },
      "riemannMetrics": {
        "criticalStripOscillationIndex": 79.3,
        "gueFitPct": 84.1,
        "poissonFitPct": 15.9,
        "spectralSpacingVariance": 0.329,
        "zeroCrossingRatePct": 55.7,
        "hurstPersistenceEst": 0.401,
        "regimeClassification": "OSCILACION_CRITICA",
        "summaryNote": "Oscilación estructurada cerca de banda crítica; requiere confirmación por ruptura de condición."
      },
      "timeMachineSummary": null,
      "nucleusEvolution": {
        "globalLevel": 6,
        "globalXp": 1155,
        "assetRecordPips": 107.1,
        "assetWinsOver5Usd": 1,
        "totalConsolidatedPips": 105.9
      },
      "candlesTail": [
        {
          "time": 1796669760,
          "open": 0.90617,
          "high": 0.90639,
          "low": 0.90605,
          "close": 0.90632,
          "volume": 837,
          "delta": 117
        },
        {
          "time": 1796669820,
          "open": 0.90632,
          "high": 0.90639,
          "low": 0.90631,
          "close": 0.90638,
          "volume": 1232,
          "delta": 172
        },
        {
          "time": 1796669880,
          "open": 0.90638,
          "high": 0.90654,
          "low": 0.90629,
          "close": 0.90645,
          "volume": 1215,
          "delta": 171
        },
        {
          "time": 1796669940,
          "open": 0.90645,
          "high": 0.90653,
          "low": 0.90638,
          "close": 0.90652,
          "volume": 1792,
          "delta": 250
        },
        {
          "time": 1796670000,
          "open": 0.90652,
          "high": 0.90658,
          "low": 0.90642,
          "close": 0.90657,
          "volume": 679,
          "delta": 95
        },
        {
          "time": 1796670060,
          "open": 0.90657,
          "high": 0.90676,
          "low": 0.90653,
          "close": 0.90668,
          "volume": 777,
          "delta": 109
        },
        {
          "time": 1796670120,
          "open": 0.90668,
          "high": 0.9068,
          "low": 0.90668,
          "close": 0.90669,
          "volume": 911,
          "delta": 127
        },
        {
          "time": 1796670180,
          "open": 0.90669,
          "high": 0.90679,
          "low": 0.90666,
          "close": 0.90675,
          "volume": 641,
          "delta": 89
        },
        {
          "time": 1796670240,
          "open": 0.90675,
          "high": 0.90694,
          "low": 0.90668,
          "close": 0.90689,
          "volume": 1357,
          "delta": 189
        },
        {
          "time": 1796670300,
          "open": 0.90689,
          "high": 0.90711,
          "low": 0.90686,
          "close": 0.90705,
          "volume": 902,
          "delta": 126
        },
        {
          "time": 1796670360,
          "open": 0.90705,
          "high": 0.90728,
          "low": 0.90697,
          "close": 0.90722,
          "volume": 642,
          "delta": 90
        },
        {
          "time": 1796670420,
          "open": 0.90722,
          "high": 0.90729,
          "low": 0.90719,
          "close": 0.90727,
          "volume": 941,
          "delta": 131
        },
        {
          "time": 1796670480,
          "open": 0.90727,
          "high": 0.90749,
          "low": 0.90723,
          "close": 0.90739,
          "volume": 716,
          "delta": 100
        },
        {
          "time": 1796670540,
          "open": 0.90739,
          "high": 0.90757,
          "low": 0.90733,
          "close": 0.90751,
          "volume": 1326,
          "delta": 186
        },
        {
          "time": 1796670600,
          "open": 0.90751,
          "high": 0.90778,
          "low": 0.90741,
          "close": 0.90771,
          "volume": 1451,
          "delta": 203
        },
        {
          "time": 1796670660,
          "open": 0.90771,
          "high": 0.90785,
          "low": 0.90769,
          "close": 0.90779,
          "volume": 845,
          "delta": 119
        },
        {
          "time": 1796670720,
          "open": 0.90779,
          "high": 0.90785,
          "low": 0.90768,
          "close": 0.90784,
          "volume": 851,
          "delta": 119
        },
        {
          "time": 1796670780,
          "open": 0.90784,
          "high": 0.90791,
          "low": 0.90775,
          "close": 0.9079,
          "volume": 1131,
          "delta": 159
        },
        {
          "time": 1796670840,
          "open": 0.9079,
          "high": 0.90802,
          "low": 0.90779,
          "close": 0.90796,
          "volume": 1402,
          "delta": 196
        },
        {
          "time": 1796670900,
          "open": 0.90796,
          "high": 0.90811,
          "low": 0.90791,
          "close": 0.90805,
          "volume": 1312,
          "delta": 184
        },
        {
          "time": 1796670960,
          "open": 0.90805,
          "high": 0.90819,
          "low": 0.90796,
          "close": 0.90816,
          "volume": 1567,
          "delta": 219
        },
        {
          "time": 1796671020,
          "open": 0.90816,
          "high": 0.90829,
          "low": 0.90815,
          "close": 0.90822,
          "volume": 1691,
          "delta": 237
        },
        {
          "time": 1796671080,
          "open": 0.90822,
          "high": 0.90835,
          "low": 0.90813,
          "close": 0.90831,
          "volume": 1223,
          "delta": 171
        },
        {
          "time": 1796671140,
          "open": 0.90831,
          "high": 0.90846,
          "low": 0.90828,
          "close": 0.90843,
          "volume": 1348,
          "delta": 188
        },
        {
          "time": 1796671200,
          "open": 0.90843,
          "high": 0.90852,
          "low": 0.90841,
          "close": 0.9085,
          "volume": 1243,
          "delta": 175
        },
        {
          "time": 1796671260,
          "open": 0.9085,
          "high": 0.90862,
          "low": 0.90849,
          "close": 0.90852,
          "volume": 1213,
          "delta": 169
        },
        {
          "time": 1796671320,
          "open": 0.90852,
          "high": 0.90863,
          "low": 0.90841,
          "close": 0.90859,
          "volume": 806,
          "delta": 112
        },
        {
          "time": 1796671380,
          "open": 0.90859,
          "high": 0.90866,
          "low": 0.90858,
          "close": 0.90862,
          "volume": 1449,
          "delta": 203
        },
        {
          "time": 1796671440,
          "open": 0.90862,
          "high": 0.90882,
          "low": 0.90851,
          "close": 0.90873,
          "volume": 628,
          "delta": 88
        },
        {
          "time": 1796671500,
          "open": 0.90873,
          "high": 0.90891,
          "low": 0.90863,
          "close": 0.9089,
          "volume": 955,
          "delta": 133
        },
        {
          "time": 1796671560,
          "open": 0.9089,
          "high": 0.90905,
          "low": 0.90883,
          "close": 0.90895,
          "volume": 863,
          "delta": 121
        },
        {
          "time": 1796671620,
          "open": 0.90895,
          "high": 0.90912,
          "low": 0.90893,
          "close": 0.90907,
          "volume": 1521,
          "delta": 213
        },
        {
          "time": 1796671680,
          "open": 0.90907,
          "high": 0.90925,
          "low": 0.90895,
          "close": 0.90918,
          "volume": 1464,
          "delta": 204
        },
        {
          "time": 1796671740,
          "open": 0.90918,
          "high": 0.90935,
          "low": 0.90913,
          "close": 0.90925,
          "volume": 765,
          "delta": 107
        },
        {
          "time": 1796671800,
          "open": 0.90925,
          "high": 0.9094,
          "low": 0.90917,
          "close": 0.90939,
          "volume": 1146,
          "delta": 160
        },
        {
          "time": 1796671860,
          "open": 0.90939,
          "high": 0.90954,
          "low": 0.9093,
          "close": 0.90952,
          "volume": 736,
          "delta": 104
        },
        {
          "time": 1796671920,
          "open": 0.90952,
          "high": 0.90961,
          "low": 0.90943,
          "close": 0.90954,
          "volume": 753,
          "delta": 105
        },
        {
          "time": 1796671980,
          "open": 0.90954,
          "high": 0.90964,
          "low": 0.90946,
          "close": 0.90964,
          "volume": 1678,
          "delta": 234
        },
        {
          "time": 1796672040,
          "open": 0.90964,
          "high": 0.90979,
          "low": 0.90958,
          "close": 0.9097,
          "volume": 784,
          "delta": 110
        },
        {
          "time": 1796672100,
          "open": 0.9097,
          "high": 0.90987,
          "low": 0.90959,
          "close": 0.90982,
          "volume": 795,
          "delta": 111
        },
        {
          "time": 1796672160,
          "open": 0.90982,
          "high": 0.91005,
          "low": 0.90974,
          "close": 0.90997,
          "volume": 1646,
          "delta": 230
        },
        {
          "time": 1796672220,
          "open": 0.90997,
          "high": 0.90998,
          "low": 0.90986,
          "close": 0.90993,
          "volume": 222,
          "delta": 74
        },
        {
          "time": 1796672280,
          "open": 0.90993,
          "high": 0.90998,
          "low": 0.90988,
          "close": 0.90996,
          "volume": 99,
          "delta": 151
        },
        {
          "time": 1796672340,
          "open": 0.90996,
          "high": 0.91021,
          "low": 0.90996,
          "close": 0.9102,
          "volume": 453,
          "delta": 123
        },
        {
          "time": 1796672400,
          "open": 0.9102,
          "high": 0.91021,
          "low": 0.9102,
          "close": 0.9102,
          "volume": 270,
          "delta": 42
            
        }
      ]
    }
  }
}
