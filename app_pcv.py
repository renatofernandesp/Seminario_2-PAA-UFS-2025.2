import streamlit as st
import numpy as np
import random
import matplotlib.pyplot as plt
import math

# ==============================================================================
# 1. FUNÇÕES DO ALGORITMO 2-OPT (Lógica Principal do PCV)
# ==============================================================================

def calculate_distance(city1_coords, city2_coords):
    """Calcula a distância euclidiana entre duas cidades."""
    return np.linalg.norm(city1_coords - city2_coords)

def create_distance_matrix(cities):
    """Cria a matriz de distâncias (custos) entre todas as cidades."""
    num_cities = len(cities)
    dist_matrix = np.zeros((num_cities, num_cities))
    for i in range(num_cities):
        for j in range(num_cities):
            if i != j:
                dist_matrix[i][j] = calculate_distance(cities[i], cities[j])
    return dist_matrix

def calculate_cost(route, dist_matrix):
    """Calcula o custo total da rota (incluindo o retorno ao início)."""
    cost = 0
    num_cities = len(route)
    for i in range(num_cities):
        city_a = route[i]
        city_b = route[(i + 1) % num_cities] # Retorna à cidade inicial (ciclo)
        cost += dist_matrix[city_a][city_b]
    return cost

def generate_initial_route(num_cities):
    """Gera uma rota inicial aleatória."""
    route = list(range(num_cities))
    random.shuffle(route)
    return route

def two_opt(dist_matrix, initial_route):
    """Algoritmo 2-Opt (Busca Local) para o PCV."""
    best_route = list(initial_route) # Cópia para não modificar a rota inicial
    num_cities = len(initial_route)
    improved = True

    while improved:
        improved = False
        current_best_cost = calculate_cost(best_route, dist_matrix)

        for i in range(num_cities - 2): # Não precisamos do último par para 'i'
            for j in range(i + 2, num_cities): # Começa dois passos à frente de i
                
                # Exceção para o fechamento do ciclo (j < num_cities - 1)
                if j == num_cities - 1 and i == 0:
                    continue 

                # 1. Cria a nova rota (troca 2-Opt) invertendo o segmento [i+1...j]
                new_route = best_route[:i + 1]
                segment_to_reverse = best_route[i + 1:j + 1]
                new_route.extend(segment_to_reverse[::-1]) # Inverte
                new_route.extend(best_route[j + 1:])

                # 2. Calcula o novo custo e avalia:
                new_cost = calculate_cost(new_route, dist_matrix)

                if new_cost < current_best_cost:
                    best_route = new_route
                    current_best_cost = new_cost
                    improved = True # Houve melhoria, reinicia a busca
                    break # Sai do loop interno e externo para recomeçar o while
            if improved:
                break
                
    return best_route, current_best_cost

# ==============================================================================
# 2. FUNÇÕES DE VISUALIZAÇÃO COM MATPLOTLIB
# ==============================================================================

def plot_route(cities, route, cost, title):
    """Desenha a rota no Streamlit usando Matplotlib compacto."""
    fig, ax = plt.subplots(figsize=(6, 4))
    
    # Coordenadas ordenadas pela rota
    ordered_coords = cities[route]
    # Adiciona a primeira cidade no final para fechar o ciclo
    full_route_coords = np.vstack([ordered_coords, ordered_coords[0]])
    
    # Cores baseadas no tipo de rota
    if "Inicial" in title:
        line_color = '#ff6b6b'
        city_color = '#ff4757'
        gradient_colors = ['#ff6b6b', '#ff5252']
    else:
        line_color = '#4ecdc4'
        city_color = '#26de81'
        gradient_colors = ['#4ecdc4', '#26de81']
    
    # Desenha a rota com estilo melhorado
    ax.plot(full_route_coords[:, 0], full_route_coords[:, 1], 
            color=line_color, linewidth=3, alpha=0.8, zorder=1)
    
    # Desenha as conexões com pontos
    ax.plot(full_route_coords[:, 0], full_route_coords[:, 1], 
            'o', color=line_color, markersize=8, alpha=0.6, zorder=2)
    
    # Desenha as cidades com destaque
    scatter = ax.scatter(cities[:, 0], cities[:, 1], 
                        color=city_color, s=200, alpha=0.9, 
                        edgecolors='white', linewidth=2, zorder=3)
    
    # Adiciona rótulos para as cidades com melhor formatação
    for i, (x, y) in enumerate(cities):
        ax.annotate(str(i), (x, y), 
                   xytext=(0, 0), textcoords='offset points',
                   ha='center', va='center', 
                   fontsize=12, fontweight='bold', color='white', zorder=4)
    
    # Destaca cidade inicial
    start_city = cities[route[0]]
    ax.scatter(start_city[0], start_city[1], 
              color='gold', s=300, alpha=0.8, 
              edgecolors='orange', linewidth=3, zorder=5, 
              marker='*', label='Início/Fim')
    
    # Configurações do gráfico com design melhorado
    ax.set_title(f"{title}\n💰 Custo Total: {cost:.2f} unidades", 
                fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel("Coordenada X", fontsize=12, fontweight='bold')
    ax.set_ylabel("Coordenada Y", fontsize=12, fontweight='bold')
    
    # Grid mais sutil
    ax.grid(True, linestyle=':', alpha=0.4, color='gray')
    
    # Fundo e bordas
    ax.set_facecolor('#fafafa')
    for spine in ax.spines.values():
        spine.set_edgecolor('#cccccc')
        spine.set_linewidth(1)
    
    # Legenda
    ax.legend(loc='upper right', framealpha=0.9)
    
    # Ajustar layout
    plt.tight_layout()
    
    return fig

# ==============================================================================
# 3. INTERFACE STREAMLIT
# ==============================================================================

def main():
    # CSS customizado para layout horizontal otimizado
    st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .main-header h1 {
        font-size: 1.5rem;
        margin: 0;
        font-weight: 600;
    }
    .metric-container {
        background: #f8f9fa;
        padding: 1.5rem 1rem;
        border-radius: 12px;
        border-left: 5px solid #667eea;
        margin: 0.5rem;
        height: 120px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        transition: transform 0.2s ease;
    }
    .metric-container:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .metric-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    .metric-label {
        font-size: 1rem;
        color: #6c757d;
        margin: 0;
        font-weight: 600;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        margin: 0.2rem 0 0 0;
        color: #667eea;
    }
    .compact-section {
        margin: 1rem 0;
        padding: 0.5rem 0;
    }
    .horizontal-container {
        display: flex;
        gap: 1rem;
        align-items: flex-start;
    }
    .route-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }
    .compact-expander {
        margin: 0.5rem 0;
    }
    .sequence-container {
        background: #f8f9fa;
        padding: 2rem 1.5rem;
        border-radius: 12px;
        border-left: 5px solid #667eea;
        margin: 0;
        height: 140px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        transition: transform 0.2s ease;
    }
    .sequence-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .sequence-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #495057;
        margin-bottom: 1rem;
        text-align: center;
    }
    .sequence-content {
        font-family: 'Courier New', monospace;
        font-size: 1.2rem;
        font-weight: 700;
        color: #667eea;
        text-align: center;
        line-height: 1.5;
        word-break: break-all;
    }
    .economy-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem 1.5rem;
        border-radius: 12px;
        text-align: center;
        margin: 0;
        height: 140px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .economy-title {
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .economy-value {
        font-size: 1.5rem;
        font-weight: 800;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header compacto
    st.markdown("""
    <div class="main-header">
        <h1>🚚 Caixeiro Viajante - Algoritmo 2-Opt</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar melhorada
    with st.sidebar:
        st.markdown("### ⚙️ Configurações do Problema")
        st.markdown("---")
        
        st.markdown("#### 🏙️ Parâmetros")
        num_cities = st.slider(
            "Número de Cidades", 
            min_value=4, max_value=20, value=8,
            help="Defina quantas cidades o caixeiro deve visitar"
        )
        
        seed = st.number_input(
            "🎯 Seed (Reprodutibilidade)", 
            min_value=0, max_value=1000, value=42,
            help="Use a mesma seed para gerar o mesmo problema"
        )
        
        st.markdown("#### 🎲 Ações")
        if st.button("🔄 Gerar Novo Problema", use_container_width=True):
            st.session_state.cities = None
            st.rerun()
        
        st.markdown("---")
        st.markdown("#### 📊 Estatísticas Rápidas")
        total_routes = math.factorial(num_cities-1)//2
        if total_routes > 1000000:
            routes_display = f"{total_routes/1000000:.1f}M"
        elif total_routes > 1000:
            routes_display = f"{total_routes/1000:.1f}K"
        else:
            routes_display = f"{total_routes:,}"
        
        st.info(f"🔢 **{routes_display}** rotas possíveis")
        
        complexity_time = "Segundos" if num_cities <= 10 else "Minutos" if num_cities <= 15 else "Horas"
        st.info(f"⏱️ Tempo estimado: **{complexity_time}**")
    
    # Gerar cidades aleatórias
    if 'cities' not in st.session_state or st.session_state.cities is None:
        np.random.seed(seed)
        random.seed(seed)
        st.session_state.cities = np.random.rand(num_cities, 2) * 100
    
    cities = st.session_state.cities
    
    # Criar matriz de distâncias
    dist_matrix = create_distance_matrix(cities)
    
    # Métricas em linha horizontal - uma única linha com 4 quadros
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-container">
            <div class="metric-icon">🏙️</div>
            <div class="metric-label">Cidades</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(num_cities), unsafe_allow_html=True)
    
    with col2:
        routes_count = math.factorial(num_cities-1)//2
        routes_display = f"{routes_count/1000000:.1f}M" if routes_count > 1000000 else f"{routes_count/1000:.1f}K" if routes_count > 1000 else f"{routes_count:,}"
        st.markdown("""
        <div class="metric-container">
            <div class="metric-icon">🛣️</div>
            <div class="metric-label">Rotas Possíveis</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(routes_display), unsafe_allow_html=True)
    
    with col3:
        avg_distance = np.mean(dist_matrix[dist_matrix > 0])
        st.markdown("""
        <div class="metric-container">
            <div class="metric-icon">📏</div>
            <div class="metric-label">Distância Média</div>
            <div class="metric-value">{:.1f}</div>
        </div>
        """.format(avg_distance), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-container">
            <div class="metric-icon">🎯</div>
            <div class="metric-label">Seed</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(seed), unsafe_allow_html=True)
    
    # Botão de execução centralizado
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        execute_button = st.button(
            "🚀 RESOLVER PROBLEMA DO CAIXEIRO VIAJANTE", 
            use_container_width=True,
            type="primary"
        )
    

    
    # Layout para visualização
    main_col1, main_col2 = st.columns([2.5, 1.5])
    
    with main_col1:
        # Área principal de visualização
        if 'results_ready' not in st.session_state:
            st.session_state.results_ready = False
    

    
    if execute_button:
        with st.spinner("Executando algoritmo 2-Opt..."):
            # Gerar rota inicial aleatória
            initial_route = generate_initial_route(num_cities)
            initial_cost = calculate_cost(initial_route, dist_matrix)
            
            # Aplicar 2-Opt
            optimized_route, optimized_cost = two_opt(dist_matrix, initial_route)
            
            # Calcular melhoria
            improvement = ((initial_cost - optimized_cost) / initial_cost) * 100
            
            # Resultados compactos
            st.markdown("### 🎉 Resultados da Otimização")
            
            # Métricas em linha
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("💰 Inicial", f"{initial_cost:.2f}")
            with col2:
                improvement_value = initial_cost - optimized_cost
                st.metric("🎯 Otimizado", f"{optimized_cost:.2f}", delta=f"-{improvement_value:.2f}", delta_color="inverse")
            with col3:
                st.metric("📈 Melhoria", f"{improvement:.1f}%")
            
            st.session_state.results_ready = True
            st.session_state.initial_route = initial_route
            st.session_state.optimized_route = optimized_route
            st.session_state.initial_cost = initial_cost
            st.session_state.optimized_cost = optimized_cost
            st.session_state.improvement = improvement
            
        # Visualizações lado a lado
        if st.session_state.results_ready:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**🎲 Rota Inicial**")
                fig_initial = plot_route(cities, st.session_state.initial_route, st.session_state.initial_cost, "Inicial")
                fig_initial.set_size_inches(6, 4)
                st.pyplot(fig_initial, use_container_width=True)
            
            with col2:
                st.markdown("**🎯 Rota Otimizada**")
                fig_optimized = plot_route(cities, st.session_state.optimized_route, st.session_state.optimized_cost, "Otimizada")
                fig_optimized.set_size_inches(6, 4)
                st.pyplot(fig_optimized, use_container_width=True)
        else:
            st.markdown("""
            <div style="background: #f8f9fa; padding: 2rem; border-radius: 10px; text-align: center; border: 2px dashed #dee2e6;">
                <h4 style="color: #6c757d;">📊 Visualização</h4>
                <p style="color: #6c757d;">Execute o algoritmo para ver os gráficos</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Seção de sequências após os resultados
    if 'results_ready' in st.session_state and st.session_state.results_ready:
        st.markdown("### 📋 Sequências de Visitação")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Sequência inicial
            initial_sequence = "".join(map(str, st.session_state.initial_route))
            if len(initial_sequence) > 20:
                initial_sequence = "".join(map(str, st.session_state.initial_route[:10])) + "..."
            
            st.markdown(f"""
            <div class="sequence-container">
                <div class="sequence-title">🎲 Rota Inicial</div>
                <div class="sequence-content">{initial_sequence}→{st.session_state.initial_route[0]}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # Sequência otimizada
            optimized_sequence = "".join(map(str, st.session_state.optimized_route))
            if len(optimized_sequence) > 20:
                optimized_sequence = "".join(map(str, st.session_state.optimized_route[:10])) + "..."
            
            st.markdown(f"""
            <div class="sequence-container">
                <div class="sequence-title">🎯 Rota Otimizada</div>
                <div class="sequence-content">{optimized_sequence}→{st.session_state.optimized_route[0]}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            # Economia
            economy = st.session_state.initial_cost - st.session_state.optimized_cost
            st.markdown(f"""
            <div class="economy-container">
                <div class="economy-title">💰 Economia Obtida</div>
                <div class="economy-value">{economy:.2f} unidades<br>({st.session_state.improvement:.1f}%)</div>
            </div>
            """, unsafe_allow_html=True)
            

    
    with main_col2:
        # Área lateral para informações complementares
        if st.session_state.results_ready:
            st.markdown("### 📊 Resumo")
            
            # Informações resumidas
            economy = st.session_state.initial_cost - st.session_state.optimized_cost
            
            st.info(f"""
            **💰 Economia Total:**  
            {economy:.2f} unidades ({st.session_state.improvement:.1f}%)
            
            **🎯 Custos:**  
            Inicial: {st.session_state.initial_cost:.2f}  
            Otimizado: {st.session_state.optimized_cost:.2f}
            """)
            
            st.success("""
            **✅ Otimização Concluída**  
            Algoritmo 2-Opt executado com sucesso!
            """)
        else:
            st.markdown("### ℹ️ Informações")
            st.info("""
            **Como usar:**  
            1. Ajuste os parâmetros na sidebar
            2. Clique em "Resolver PCV"
            3. Visualize os resultados
            """)

    # Informações do algoritmo no final da página
    st.markdown("---")
    with st.expander("🧠 Sobre o Algoritmo 2-Opt", expanded=False):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **🔄 Como Funciona:**
            1. **Início:** Rota inicial aleatória
            2. **Busca:** Testa trocas de segmentos
            3. **Seleção:** Mantém melhor solução
            4. **Iteração:** Repete até convergência
            
            **✅ Vantagens:**
            - Rápido e eficiente
            - Sempre melhora a solução
            - Simples de implementar
            """)
        
        with col2:
            st.markdown("""
            **⚠️ Limitações:**
            - Pode ficar em ótimo local
            - Não garante solução global
            
            **📊 Complexidade:**
            - Tempo: O(n²) por iteração
            - Espaço: O(n) para armazenar rota
            - Convergência: Geralmente rápida
            """)

if __name__ == "__main__":
    main()