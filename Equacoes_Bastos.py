import math

'''
Variáveis predefinidas
gama_f = 1.4
gama_c = 1.4        # coeficiente de ponderação de segurança aplicado à resistência do concreto
gama_s = 1.15       # coeficiente de ponderação da segurança aplicado à resistência do aço

Densidades predefinidas
ro_c = 25 kN/m3     # concreto
'''



class Sapata_Isolada:
    """Funções para cálculo de sapatas isoladas"""

    def carga_vertical_centrada(self, N_gk: float = 0, N_qk: float = 0, N_k: float = 0, N_sap: float = 0, K_maj: float = 0.05, gama_f: float = 1.4) -> tuple[float, float]:
        """Cálculo da carga solicitante de cálculo

        Args:
            N_gk (float, optional): carga característca vertical devida às ações permanentes.
            N_qk (float, optional): carga característca vertical devida às ações variáveis.
            N_k (float, optional): carga característca vertical total.
            N_sap (float, optional): carga característica vertical devida ao peso da sapata e do solo acima dela.
            K_maj (float, optional): coeficiente majorador da carga vertical das ações permanentes.
            gama_f (float, optional): coeficiente de majoração de cargas para concreto armado.

        Returns:
            tuple[float, float]:
                N_sk (carga solicitante característica em kN),
                N_sd (carga solicitante de cálculo em kN).
        """
        if N_sap != 0:
            if N_k != 0:
                N_sk = N_k + N_sap
            else:
                N_sk = N_gk + N_qk + N_sap
        else:
            if N_k != 0:
                N_sk = K_maj * N_k
            else:
                N_sk = K_maj * N_gk + N_qk
        N_sd = gama_f * N_sk

        return N_sk, N_sd

    def area_da_sapata(self, N_sd: float, N_sk: float, R_dsolo: float = 0, P_adm: float = 0) -> float:
        """Área da sapata

        Args:
            N_sk (float): carga solicitante característica em kN.
            N_sd (float): carga solicitante de cálculo em kN.
            R_dsolo (float, optional): resistência de cálculo do solo em kN/m².
            P_adm (float, optional): tensão admissível do solo em kN/m².

        Returns:
            float:
                S_est (área estimada da sapata em metros quadrados).
        Raises:
            ValueError: se ambos R_dsolo e P_adm não têm valores passados.
        """
        if R_dsolo != 0:
            S_est = N_sd / R_dsolo
        elif P_adm != 0:
            S_est = N_sk / P_adm
        else:
            raise ValueError

        return S_est

    def base_da_sapata(self, a: float, b: float, S_est: float, balanco_igual: bool = True, R: float = 1) -> tuple[float, ...]:
        """Detalhamento da sapata (dimensões em planta)

        Args:
            a (float): lado 1 do pilar em metros.
            b (float): lado 2 do pilar em metros.
            S_est (float): área estimada da sapata em metros quadrados.
            balanco_igual (bool, optional): define se os balanços são iguais nas duas direções.
            R (float, optional): razão entre os lados 1 e 2 (A / B), com valores entre 1 e 3.

        Returns:
            tuple[float, ...]:
                A (lado 1 da sapata em metros),
                B (lado 2 da sapata em metros),
                S_sap (área da sapata em metros quadrados),
                c_a (balanço do lado 1 da sapata em metros),
                c_b (balanço do lado 2 da sapata em metros).
        """
        if balanco_igual:
            B = (b - a) / 2 + math.sqrt(math.pow(b - a, 2) / 4 + S_est)
            if B % 0.05 > 0:
                B = (B // 0.05) * 0.05 + 0.05
            if B < 0.6:
                B = 0.6
            A = B + a - b
            if A % 0.05 > 0:
                A = (A // 0.05) * 0.05 + 0.05
            if A < 0.6:
                A = 0.6
        else:
            B = math.sqrt(S_est / R)
            if B % 0.05 > 0:
                B = (B // 0.05) * 0.05 + 0.05
            if B < 0.6:
                B = 0.6
            A = B * R
            if A % 0.05 > 0:
                A = (A // 0.05) * 0.05 + 0.05
            if A < 0.6:
                A = 0.6
        S_sap = A * B
        c_a = (A - a) / 2
        c_b = (B - b) / 2

        return A, B, S_sap, c_a, c_b

    def altura_da_sapata_rigida(self, A: float, B: float, a: float, b: float, cobrimento: float, bitola_1: float, bitola_2: float, l_b: float, bf: float) -> tuple[float, ...]:
        """Cálculo da altura da sapata, considerando-a como sapata rígida

        Args:
            A (float): lado 1 da sapata em metros.
            B (float): lado 2 da sapata em metros.
            a (float): lado 1 do pilar em metros.
            b (float): lado 2 do pilar em metros.
            l_b (float): comprimento de ancoragem básico em metros.
            cobrimento (float): cobrimento da armadura da sapata em metros.
            bitola_1 (float): diâmetro das barras de aço do lado 1 da sapata em metros.
            bitola_2 (float): diâmetro das barras de aço do lado 2 da sapata em metros.
            bf (float): comprimento do colarinho, apoio da forma do pilar, em metros.

        Returns:
            tuple[float, ...]:
                H (limite de rígidez),
                h (altura da sapata em metros),
                d (altura útil da sapata em metros),
                h1 (altura da inclinação da parte superior da sapata em metros),
                h0 (altura das faces verticais nas extremidades da sapata em metros),
                alfa_incl (ângulo da superfície inclinada da sapata em graus).
        """
        H = max((A - a) / 3, (B - b) / 3)
        if H % 0.05 > 0:
            h = (H // 0.05) * 0.05 + 0.05
        else:
            h = H
        d = h - cobrimento - max(bitola_1, bitola_2) / 2
        if d < l_b:
            h = h - d + l_b
            if h % 0.05 > 0:
                h = (d // 0.05) * 0.05 + 0.05
            d = h - cobrimento - max(bitola_1, bitola_2) / 2
        if d % 0.05 > 0:
            d = (d // 0.05) * 0.05

        h1 = (min(A - a, B - b) - 2 * bf) * math.tan(math.radians(30)) / 2
        h0 = max(h / 3, 0.2, h - h1)
        if h0 % 0.05 > 0:
            h0 = (h0 // 0.05) * 0.05 + 0.05
        h1 = h - h0
        alfa_incl = math.degrees(math.atan(h1 * 2 / (min(A - a, B - b) - 2 * bf)))

        return H, h, d, h0, h1, alfa_incl

    def peso_da_sapata_e_solo(self, A: float, B: float, a: float, b: float, bf: float, h: float, h0: float, h1: float, ro_solo: float, ro_c: float = 25) -> tuple[float, ...]:
        """Cálculo do peso da sapata e do solo acima dela

        Args:
            A (float): lado 1 da sapata em metros.
            B (float): lado 2 da sapata em metros.
            a (float): lado 1 do pilar em metros.
            b (float): lado 2 do pilar em metros.
            bf (float): comprimento do colarinho, apoio da forma do pilar, em metros.
            h (float): altura da sapata em metros.
            h0 (float): altura das faces verticais nas extremidades da sapata em metros.
            h1 (float): altura da inclinação da parte superior da sapata em metros.
            ro_solo (float): densidade do solo em kN/m³.
            ro_c (float): densidade do concreto em kN/m³.

        Returns:
            tuple[float, ...]:
                V_base (volume da base da sapata em m³),
                V_tronco_piramide (volume do tronco de pirâmide da sapata em m³),
                G_sap (carga da sapata em kN),
                G_solo (carga do solo em kN).
        """
        V_base = A * B * h0
        V_tronco_piramide = h1 * (A * B + math.sqrt(A * B * (a + 2 * bf) * (b + 2 * bf)) + (a + 2 * bf) * (b + 2 * bf)) / 3
        G_sap = (V_base + V_tronco_piramide) * ro_c
        G_solo = (A * B * h - (V_base + V_tronco_piramide)) * ro_solo

        return V_base, V_tronco_piramide, G_sap, G_solo

    def momentos_fletores_internos_solicitados(self, c_a: float, c_b: float, h: float, A: float, B:float, a: float, b: float, N_sd: float, S_sap: float) -> tuple[float, ...] | str:
        """Determinação dos momentos fletores internos solicitantes para sapatas sem cargas excêntricas

        Args:
            c_a (float): balanço do lado 1 da sapata em metros.
            c_b (float): balanço do lado 2 da sapata em metros.
            h (float): altura da sapata em metros.
            A (float): lado 1 da sapata em metros.
            B (float): lado 2 da sapata em metros.
            a (float): lado 1 do pilar em metros.
            b (float): lado 2 do pilar em metros.
            N_sd (float): carga solicitante de cálculo em kN.
            S_sap (float): área da sapata em metros quadrados.

        Returns:
            tuple[float, ...] | str:
                p_d (pressão uniforme no solo),
                x_A (distância da seção de referência S_1A à extremidade da sapata),
                x_B (distância da seção de referência S_1B à extremidade da sapata),
                M_1Ad (momento fletor na seção de referência S_1A),
                M_1Bd (momento fletor na seção de referência S_1B),
                "aumente a área da sapata" (caso seja necessário aumentar a área da sapata),
                "aumente a altura da sapata" (caso seja necessário aumentar a altura da sapata).

        Raises:
            NotImplementedError: caso não tenha metodo de comparação para retornar uma str.
        """
        if 0.5 <= c_a / h <= 2 and 0.5 <= c_b / h <= 2 :
            p_d: float = N_sd / S_sap
            x_A = c_a + 0.15 * a
            x_B = c_b + 0.15 * b
            M_1Ad = p_d * math.pow(x_A, 2) * B / 2
            M_1Bd = p_d * math.pow(x_B, 2) * A / 2

            return p_d, x_A, x_B, M_1Ad, M_1Bd

        elif 0.5 > c_a / h or 0.5 > c_b / h:
            return str("aumente a área da sapata")

        elif c_a / h > 2 or c_b / h > 2 :
            return str("aumente a altura da sapata")

        else:
            raise NotImplementedError

    def armadura_de_flexao(self, M_1Ad: float, M_1Bd: float, d: float, f_yk: int, A: float, B: float, cobrimento: float, bitola_1: float, bitola_2: float, h0: float, l_b_sap_A: float, l_b_sap_B: float, gama_s: float = 1.15) -> tuple[float, ...]:
        """Cálculo da armadura de flexão

        Args:
            M_1Ad (float): momento fletor na seção de referência S_1A.
            M_1Bd (float): momento fletor na seção de referência S_1B.
            d (float): altura da sapata em metros.
            f_yk (int): resistência característica ao escoamento do aço.
            A (float): lado 1 da sapata em metros.
            B (float): lado 2 da sapata em metros.
            cobrimento (float): cobrimento da armadura da sapata em metros.
            bitola_1 (float): diâmetro das barras de aço do lado 1 da sapata em metros.
            bitola_2 (float): diâmetro das barras de aço do lado 2 da sapata em metros.
            h0 (float): altura das faces verticais nas extremidades da sapata em metros.
            l_b_sap_A (float): comprimento de ancoragem para a barra da sapata do lado 1 em metros.
            l_b_sap_B (float): comprimento de ancoragem para a barra da sapata do lado 2 em metros.
            gama_s (float, optional): coeficiente de ponderação da segurança aplicado à resistência do aço.

        Returns:
            tuple[float, ...]:
        """
        # área da armadura
        A_sA = M_1Ad / (0.85 * d * f_yk / gama_s)            # comprimento em A, distribuída ao longo de B
        A_sB = M_1Bd / (0.85 * d * f_yk / gama_s)            # comprimento em B, distribuída ao longo de A

        # área de armadura por metro de largura
        Tx_A = A_sA / ((B - 2 * cobrimento) / 100)
        Tx_B = A_sB / ((A - 2 * cobrimento) / 100)

        # número de barras
        S_bit_1 = math.pow(bitola_1 / 2, 2) * math.pi   # em metros quadrados
        S_bit_2 = math.pow(bitola_2 / 2, 2) * math.pi   # em metros quadrados
        barras_A = A_sA / S_bit_1
        barras_B = A_sB / S_bit_2

        if barras_A % 1 > 0:
            barras_A = barras_A // 1 + 1
        if barras_B % 1 > 0:
            barras_B = barras_B // 1 + 1

        # taxa de armadura
        rho_A = barras_A * S_bit_1 / d
        rho_B = barras_B * S_bit_2 / d

        # espaçamento
        s_A = (B - 2 * cobrimento) / barras_A
        s_B = (A - 2 * cobrimento) / barras_B

        # ancoramento
        gancho_A_v = ((h0 - 2 * cobrimento - bitola_1) // 0.05) * 0.05
        gancho_A_incl = ((l_b_sap_A - gancho_A_v) // 0.05) * 0.05 + 0.05
        gancho_B_v = ((h0 - 2 * cobrimento - bitola_2) // 0.05) * 0.05
        gancho_B_incl = ((l_b_sap_B - gancho_B_v) // 0.05) * 0.05 + 0.05

        return A_sA, A_sB, Tx_A, Tx_B, S_bit_1, S_bit_2, barras_A, barras_B, rho_A, rho_B, s_A, s_B, gancho_A_v, gancho_A_incl, gancho_B_v, gancho_B_incl




















    def comprimento_de_ancoragem_basico(self, bitola: float, f_ck: int, f_yk: int = 500, gama_c: float = 1.4, gama_s: float = 1.15) -> tuple[float, ...]:
        """Cálculo do comprimento de ancoragem básico

        Args:
            bitola (float): diâmetro das barras de aço em milimetros.
            f_ck (int): resistência característica do concreto à compressão.
            f_yk (int, optional): resistência característica do aço estrutural em MPa.
            gama_c (float, optional): coeficiente de ponderação de segurança aplicado à resistência do concreto.
            gama_s (float, optional): coeficiente de ponderação da segurança aplicado à resistência do aço.

        Returns:
            tuple[float, ...]:
                eta_1 (parâmetro que considera a rugosidade da barra de aço),
                eta_2 (parâmetro que considera a posição da barra na peça, boa ou má aderência),
                eta_3 (parâmetro que considera o diâmetro da barra),
                f_ctd (resistência de cálculo do concreto à tração direta),
                f_bd (resistência de aderência de cálculo da armadura passiva),
                l_b (comprimento de ancoragem básico).
        """
        if f_yk == 500:
            eta_1 = 2.25
        else:
            eta_1 = 1.0
        eta_2 = 1
        if bitola < 32:
            eta_3 = 1.0
        else:
            eta_3 = (132 - bitola) / 100
        f_ctd = 0.21 / gama_c * math.pow(f_ck, 2 / 3)
        f_bd = eta_1 * eta_2 * eta_3 * f_ctd
        l_b = max((bitola / 4) * (f_yk / gama_s) / f_bd, 25 * bitola)

        return eta_1, eta_2, eta_3, f_ctd, f_bd, l_b

    def comprimento_de_ancoragem_necessario(self, l_b: float, bitola: float, A_s_calc: float, A_s_ef: float, gancho: bool = False) -> tuple[float, ...]:
        """Cálculo do comprimento de ancoragem necessário

        Args:
            l_b (float): comprimento de ancoragem básico.
            bitola (float): diâmetro das barras de aço em milimetros.
            A_s_calc (float): área de armadura calculada.
            A_s_ef (float): área de armadura efetivamente disposta.
            gancho (bool, optional): existência ou não de gancho.

        Returns:
            tuple[float, ...]:
                alfa_anc (parâmetro que considera a existência de gancho),
                l_b_min (comprimento de ancoragem mínimo),
                l_b_nec (comprimento de ancoragem necessário)
        """
        if gancho:
            alfa_anc = 0.7
        else:
            alfa_anc = 1.0
        l_b_min = max(0.3 * l_b, 10 * bitola, 10) # 10 centímetros
        l_b_nec = max(alfa_anc * l_b * A_s_calc / A_s_ef, l_b_min)

        return alfa_anc, l_b_min, l_b_nec
























