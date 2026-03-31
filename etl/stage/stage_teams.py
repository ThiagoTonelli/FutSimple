import core.api.request as _Request
import core.etl.etl as _Etl
import pandas as pd

class StageTeams(_Etl):

    def __init__(self, request:_Request):
        super().__init__(request)
        self.df = pd.DataFrame()

    def extract(self):
        self.request.url = 'https://sports.bzzoiro.com/api/teams/?country=Brazil'
        self.df = pd.DataFrame(self.request.get().get('results'))

    def transform(self, data):
        self.df = self.df.rename(columns={
            'id': 'team_id',
            'api_id': 'team_api_id',
            'name': 'team_name',
            'short_name': 'team_short_name',
            'country': 'team_country'
        })

    def load(self, transformed_data):
        self.df.to_sql('teams', con=self.request.db_engine, if_exists='replace', index=False)


