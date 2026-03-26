class etl:
    
    def __init__(self, request):
        self.request = request
    
    def extract(self):
        return self.request.get()
    
    def transform(self, data):
        # Implementar lógica de transformação dos dados
        return data
    
    def load(self, transformed_data):
        # Implementar lógica de carregamento dos dados
        pass
    
    def run(self):
        data = self.extract()
        transformed_data = self.transform(data)
        self.load(transformed_data)