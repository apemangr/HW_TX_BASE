import pcbnew

def organizar_resistencias_zig_zag_arriba():
    board = pcbnew.GetBoard()
    
    # --- CONFIGURACIÓN ---
    start_ref = 16       
    end_ref = 96         
    
    start_x = 100        
    start_y = 80         # Esta será ahora la posición MÁS BAJA (R16 estará aquí)
    
    col_dist = 6         # Separación horizontal
    
    # Tu paso vertical (1.75mm según tu código)
    row_pitch = 3.5 / 2        
    
    # --- PROCESO ---
    for i in range(start_ref, end_ref + 1):
        ref = f"R{i}"
        fp = board.FindFootprintByReference(ref)
        
        if fp:
            idx = i - start_ref
            
            # 0 = Izquierda, 1 = Derecha
            col_index = idx % 2 
            
            # Fila base
            base_row_index = idx // 2
            
            # Desfase para el zig-zag
            y_offset = 0
            if col_index == 1:
                y_offset = row_pitch / 2
            
            # Coordenadas finales
            x_pos = start_x + (col_index * col_dist)
            
            # --- EL CAMBIO ESTÁ AQUÍ ---
            # Antes: start_y + (...) -> Iba hacia abajo
            # Ahora: start_y - (...) -> Va hacia arriba (restar Y es subir)
            y_pos = start_y - ((base_row_index * row_pitch) + y_offset)
            
            # Aplicar posición
            fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x_pos), pcbnew.FromMM(y_pos)))
            
            # Rotación (KiCad 9)
            fp.SetOrientation(pcbnew.EDA_ANGLE(0, pcbnew.DEGREES_T)) 
            
            print(f"Colocada {ref}: X={x_pos}, Y={y_pos}")
        else:
            print(f"Advertencia: No se encontró {ref}")

    pcbnew.Refresh()

# Ejecutar
organizar_resistencias_zig_zag_arriba()
