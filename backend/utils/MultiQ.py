from config.database import(ai_collection)
from config.gmeini import(client)

def Multiquery(query):
    ans=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"""this is the query {query} and think about this it should generate a multiple queries but it should be realted to query only and relatable"""
    )
    return ans.text
