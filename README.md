# Volatility Hidden Markov Model (HMM)

A hidden Markov model inferring the latent volatility regime (two-state) from the FTSE 100 daily returns. Implemented from scratch in NumPy with out-of-sample evaluation.

## Question
Can a two-state hidden Markov model of the FTSE 100 daily returns give an early indication of turbulent markets or can it only recognise
turbulence once it has begun?

The two states of the HMM are calm and turbulent. We say that the model gives an early indication of turbulence if the forecast probability rises while the market remains looking calm. 

## Data

We work with the daily closing prices of the FTSE 100 index which are downloaded from Yahoo Finance using `yfinance`. The model is fitted to daily log returns,

$$
r_t = \log\left(\frac{P_t}{P_{t-1}}\right),
$$

where $P_t$ is thei closing price on day $t$. We do this calculation as a pre-processing step on the whole dataset, before we do a train-test split. 

| Set      | Period                            | Use                           |
|----------|-----------------------------------|-------------------------------|
| Training (4799 rows) | 1 January 2000 – 31 December 2018 | Fitting the model             |
| Test (1914 rows)    | 1 January 2019 – 31 July 2026     | Out-of-sample evaluation  |

We drop days with no closing price and consecutive trading days are treated as one time step apart, even though there are weekends or holidays between them. The test period starts a year before COVID, so we can analyse if the forecasted probability of a turbulent state rose before the markets drastically fell. We will define this as whether the one-day lookahead forecast probability of turbulent exceeded 0.6 on at least five consecutive trading days between 1 January and 14 February 2020, since the crash occured only a few weeks later. I chose five days as my window since it's the length of the working week.



## Method

## Results 

## Limitations

## Install and run
This project was developed with the `uv` package management system. 

### Install
Clone the repository, then install using `uv sync`.

### Run
Experiment not yet available. For now only a basic test is implemented. This can be run using `uv run pytest`. 

