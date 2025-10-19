# Azure AI Content Safety

This repository contains a sample application for the Azure AI Content Safety service.

## Prerequisites

1. Have an active Azure subscription.
2. Have `python3` installed locally.
3. `pip` installed locally.

## How to run

1. Create your `Azure AI Content Safety` resource in the Azure Portal
2. Create your `.env` and put the resource's **Key** and **Endpoint** in it as it is in the `.env.example`.
3. Setup `venv` by running `python3 -m venv .venv`
4. Activate `venv` by running `venv/bin/activate`
5. Install all dependencies in the `requirements.txt` by running `pip install -r requirements.txt`
6. Run the app by running `python3 safety.py`

## References

*   [Azure AI Content Safety Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/overview)
*   [Azure AI Content Safety API Reference](https://learn.microsoft.com/rest/api/content-safety/)
