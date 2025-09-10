def  eliminar_usuario_por_id(listemployeds, id_search):
    for employedSelected in listemployeds:
        if employedSelected.get("id")== id_search:
            listemployeds.remove(employedSelected)
            return True
        print("no se ha podido encontrar el id")
        return False