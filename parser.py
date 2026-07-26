def extract_marketing_context(raw_json: dict) -> dict:
    """
    Extrae únicamente la información clave del JSON gigante 
    para enviarle a la IA y ahorrar tokens.
    """
    
    # 1. Product Information
    product_info = raw_json.get("Product Information", {})
    
    # 2. Avatar Research (Público objetivo)
    avatar_info = raw_json.get("Avatar Research", {})
    
    # 3. Problem & Pain Research (Puntos de dolor)
    pain_info = raw_json.get("Problem & Pain Research", {})
    
    # 4. Solution Narrative Research (Mecanismo y solución)
    solution_info = raw_json.get("Solution Narrative Research", {})
    
    # 5. Ingredient / Claims Research (Límites legales y promesas)
    claims_info = raw_json.get("Ingredient Claims Research", {})

    # Armamos la estructura limpia
    clean_context = {
        "producto": {
            "nombre": product_info.get("nombre") or product_info.get("product_name", "Producto"),
            "beneficios_clave": product_info.get("beneficios") or product_info.get("key_benefits", []),
            "caracteristicas": product_info.get("caracteristicas") or product_info.get("features", [])
        },
        "avatar": {
            "perfil": avatar_info.get("perfil") or avatar_info.get("target_audience", ""),
            "dolores": avatar_info.get("dolores") or avatar_info.get("pains", []),
            "deseos": avatar_info.get("deseos") or avatar_info.get("desires", []),
            "objeciones": avatar_info.get("objeciones") or avatar_info.get("objections", [])
        },
        "problema_y_solucion": {
            "problema_principal": pain_info.get("problema_principal", ""),
            "narrativa_solucion": solution_info.get("narrativa", ""),
            "mecanismo_unico": solution_info.get("mecanismo", "")
        },
        "compliance_claims": {
            "claims_permitidos": claims_info.get("claims_permitidos", []),
            "claims_prohibidos": claims_info.get("claims_riesgosos", [])
        }
    }
    
    return clean_context