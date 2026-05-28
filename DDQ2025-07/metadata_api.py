import tableauserverclient as TSC
import os
from dotenv import load_dotenv
import urllib3
import pandas as pd

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

graphql_query = """
query ddq_workbooks {
  workbooks(filter: {projectName: "Samples"}) {
    id
    name
    luid
    vizportalUrlId
    projectName
    owner {
      luid
      name
    }
  }
}

"""

def get_tableau_server():
    load_dotenv()
    token_name = os.getenv('PAT_TOKEN_NAME')
    token_secret = os.getenv('PAT_TOKEN_SECRET')
    tableau_url = os.getenv('TABLEAU_URL')
    tableau_site = os.getenv('TABLEAU_SITE')

    if not token_name or not token_secret:
        raise ValueError("PAT token name and secret must be set in the .env file")
    
    tableau_auth = TSC.PersonalAccessTokenAuth(token_name, token_secret, tableau_site)
    server = TSC.Server(tableau_url, use_server_version=False)
    server.version = '3.22'
    server.add_http_options({'verify': False})
    server.auth.sign_in(tableau_auth)
    return server

def main():
    server = get_tableau_server()
    response = server.metadata.query(graphql_query)
    data = response['data']['workbooks']
    df = pd.DataFrame(data)
    print(df)

if __name__ == "__main__":
    main()