To create the conda environment please run the following:
```bash
conda env create -f environment.yaml
```

## Setup Requirements

Add the following environment variables to your `.env` file:

```
# User/Password Login (to retrieve system IDs)
SIGEN_USERNAME=your_username
SIGEN_PASSWORD=your_password

# API Key Login (to request onboarding)
SIGEN_API_KEY=your_api_key
SIGEN_API_SECRET=your_api_secret

# Base URL
BASE_URL=https://api.sigenergy.com
```

## Onboarding Workflow

### Step 1: Retrieve System IDs
Use your username and password to fetch your system IDs from Sigen:

```bash
python -m client.userconnection
```

This script:
- Logs in using `SIGEN_USERNAME` and `SIGEN_PASSWORD`
- Retrieves all systems associated with your account
- Writes the system IDs to `system.json` for reference

**Note:** System IDs are only accessible via the User/Password login method.

### Step 2: Request Onboarding
Once you have the system IDs from Step 1, use your API key credentials to request onboarding:

```bash
python -m client.onboard
```

This script:
- Uses `SIGEN_API_KEY` and `SIGEN_API_SECRET` to authenticate
- Sends onboarding requests for all systems in `system.json`
- Returns a response indicating which systems have been queued for approval

**Important:** The API will return error code `1116` for systems that are still pending owner approval.

### Step 3: Approve Onboarding Email
After running `client.onboard`, you will receive an onboarding approval email from Sigen. 
**All property owners/managers must approve the email** before the systems can be fully authenticated.

### Step 4: Verify Systems Are Active
Once all owners have approved, verify systems are now fully authenticated using your API credentials:

```bash
python -m client.keyconnection
```

All systems should now show `'isActivate': True` and `'status': 'Normal'`.

### Step 5: Verify in Developer Dashboard (Optional)
You can also verify that systems are properly associated with your application in the **Sigen Developer Cloud Dashboard**:

1. Go to: https://developer.sigencloud.com/dashboard/auth
2. Navigate to **Authentication** section
3. All systems should appear with:
   - **Authentication Type:** `onboard&offboard`
   - **Authentication Time:** Current timestamp showing successful onboarding

## Energy Data Retrieval

After successful onboarding, use `client.energy_stats` to retrieve energy generation and monitoring data from all authenticated systems.