class etl:
    
    def __init__(self, request):
        self.request = request
    
    def extract(self):
        raise NotImplementedError("Implementar lógica de extração dos dados")
    
    def transform(self, data):
        raise NotImplementedError("Implementar lógica de transformação dos dados")
    
    def load(self, transformed_data):
        raise NotImplementedError("Implementar lógica de carregamento dos dados")
    
    def run(self):
        data = self.extract()
        transformed_data = self.transform(data)
        self.load(transformed_data)