import importlib.util, sys
print('Python', sys.version)
for pkg in ['numpy','pandas','sklearn','matplotlib','pytest','streamlit','torch','transformers','fastapi','chromadb','langchain','llama_index']:
    print(pkg, 'OK' if importlib.util.find_spec(pkg) else 'not installed yet')
