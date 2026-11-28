To create the conda environment please run the following:
conda env create -f environment.yaml

## Energy flow

Install the Sigen Open Platform skill and Node.js 18.17 or newer. Then run:

```powershell
python -m client.connection
```

This script uses the SIGEN_USERNAME and SIGEN_PASSWORD variables
It writes the system config dictionary into system.json.
This then has all the ids you need to then onboard them to our app.

## Test AppKey onboarding

`python -m client.onboard` sends an onboarding request for the numeric Stables
`station_id` from `config.json`, using `SIGENERGY_API_KEY`,
`SIGENERGY_API_SECRET`, and `BASE_URL` from the environment or `.env`.
Pass another configuration name, such as `Granary`, to test that station.
The response includes per-system results; a top-level success code alone does
not mean owner approval is complete.

Onboarding changes application access and may affect operation if the
application is configured for VPP dispatch. Check that setting in the Sigen
developer portal before running the command.