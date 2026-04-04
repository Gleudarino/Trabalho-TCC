import math

'''
Variáveis predefinidas
gama_f = 1.4
gama_c = 1.4
gama_s = 1.15       # coeficiente de ponderação da segurança do aço

Densidades predefinidas
ro_c = 25 kN/m3     # concreto
'''


class Sapata_Isolada:

    def carga_solicitante_de_cálculo(self, G_k: float, Q_k: float, G_peso: float = 0, gama_f: float = 1.4) -> tuple[float, float]:
        """Cálculo da carga solicitante de cálculo
        Args:
            G_k (float): carga característca vertical devida às ações permanentes.
            Q_k (float): carga característca vertical devida às ações variáveis.
            G_peso (float, optional): carga característica vertical devida ao peso da sapata e do solo acima dela.
            gama_f (float, optional): coeficiente de majoração de cargas para concreto armado.
        Returns:
            tuple[float, float]:
                N_sk (carga solicitante característica),
                N_Sd (carga solicitante de cálculo).
        """
        if G_peso == 0:
            N_sk = G_k + Q_k + 0.1 * G_k
        else:
            N_sk = G_k + Q_k + G_peso

        N_sd = gama_f * N_sk

        return N_sk, N_sd

    def área_da_sapata(self, N_sd: float, N_sk: float, R_dsolo: float = 0, sigma_admsolo: float = 0) -> float:
        """Área da sapata
        Args:
            N_sk (float): carga solicitante característica.
            N_sd (float): carga solicitante de cálculo.
            R_dsolo (float, optional): resistência de cálculo do solo.
            sigma_admsolo (float, optional): tensão admissível do solo.
        Returns:
            float:
                S_sap (área estimada da sapata em metros quadrados).
        """
        if R_dsolo != 0:
            S_sap = N_sd / R_dsolo
        elif sigma_admsolo != 0:
            S_sap = N_sk / sigma_admsolo

        return S_sap

    def dimensões_da_sapata(self, b1: float, b2: float, S_sap: float) -> tuple[float, float]:
        """Detalhamento da sapata (dimensões em planta)
        Args:
            b1 (float): lado 1 do pilar em metros.
            b2 (float): lado 2 do pilar em metros.
            S_sap (float): área estimada da sapata em metros quadrados.
        Returns:
            tuple[float, float]:
                B1 (lado 1 da sapata em metros),
                B2 (lado 2 da sapata em metros).
        """
        B1 = (b1 - b2) / 2 + math.sqrt(math.pow(b1 - b2, 2) / 4 + S_sap)
        if B1 % 0.05 > 0:
            B1 = (B1 // 0.05) * 0.05 + 0.05
        if B1 < 0.6:
            B1 = 0.6

        B2 = S_sap / B1
        if B2 % 0.05 > 0:
            B2 = (B2 // 0.05) * 0.05 + 0.05
        if B2 < 0.6:
            B2 = 0.6

        return B1, B2

    def altura_da_sapata_rígida(self, B1: float, B2: float, b1: float, b2: float, cobrimento: float, bitola_1: float, bitola_2: float, bf: float = 0.025) -> tuple[float, ...]:
        """Cálculo da altura da sapata, considerando-a como sapata rígida
        Args:
            B1 (float): lado 1 da sapata em metros.
            B2 (float): lado 2 da sapata em metros.
            b1 (float): lado 1 do pilar em metros.
            b2 (float): lado 2 do pilar em metros.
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
                alfa (ângulo da superfície inclinada da sapata em graus).
        """
        H = max((B1 - b1) / 3, (B2 - b2) / 3)
        if H % 0.05 > 0:
            h = (H // 0.05) * 0.05 + 0.05
        else:
            h = H
        d = h - cobrimento - max(bitola_1, bitola_2) / 2
        if d % 0.05 > 0:
            d = (d // 0.05) * 0.05

        h1 = (min(B1 - b1, B2 - b2) - 2 * bf) * math.tan(math.radians(30)) / 2
        h0 = max(h / 3, 0.2, h - h1)
        if h0 % 0.05 > 0:
            h0 = (h0 // 0.05) * 0.05 + 0.05
        h1 = h - h0
        alfa = math.degrees(math.atan(h1 * 2 / (min(B1 - b1, B2 - b2) - 2 * bf)))

        return H, h, d, h0, h1, alfa

    def peso_da_sapata_e_solo(self, B1: float, B2: float, b1: float, b2: float, bf: float, h: float, h0: float, h1: float, ro_solo: float, ro_c: float = 25) -> tuple[float, ...]:
        """Cálculo do peso da sapata e do solo acima dela
        Args:
            B1 (float): lado 1 da sapata em metros.
            B2 (float): lado 2 da sapata em metros.
            b1 (float): lado 1 do pilar em metros.
            b2 (float): lado 2 do pilar em metros.
            bf (float): comprimento do colarinho, apoio da forma do pilar, em metros.
            h (float): altura da sapata em metros.
            h0 (float): altura das faces verticais nas extremidades da sapata em metros.
            h1 (float): altura da inclinação da parte superior da sapata em metros.
            ro_solo (float): densidade do solo em kN/m³.
            ro_c (float): densidade do concreto em kN/m³.

        """
        V_base = B1 * B2 * h0
        V_tronco_piramide = h1 * (B1 * B2 + math.sqrt(B1 * B2 * (b1 + 2 * bf) * (b2 + 2 * bf)) + (b1 + 2 * bf) * (b2 + 2 * bf)) / 3
        G_sap = (V_base + V_tronco_piramide) * ro_c
        G_solo = (B1 * B2 * h - (V_base + V_tronco_piramide)) * ro_solo

        return V_base, V_tronco_piramide, G_sap, G_solo

    def armadura_e_espaçamento(self, N_sd: float, B1: float, B2: float, b1: float, b2: float, d: float, bitola_1: float, bitola_2: float, f_yk: float = 50, gama_s: float = 1.15) -> tuple[float, ...]:
        """Cálculo da armadura
        Args:
            N_sd (float): carga solicitante de cálculo.
            B1 (float): lado 1 da sapata em metros.
            B2 (float): lado 2 da sapata em metros.
            b1 (float): lado 1 do pilar em metros.
            b2 (float): lado 2 do pilar em metros.
            d (float): altura útil da sapata em metros.
            bitola_1 (float): diâmetro das barras de aço do lado 1 da sapata em metros.
            bitola_2 (float): diâmetro das barras de aço do lado 2 da sapata em metros.
            f_yk (float): tensão de escoamento do aço característica em kN/cm².
            gama_s (float): coeficiente de ponderação da segurança do aço.
        Returns:
            tuple[float, ...]:
                R_sd1 (),
                R_sd2 (),
                A_s1 (),
                A_s2 ()

        """
        R_sd1 = N_sd * (B1 - b1) / (8 * d)
        R_sd2 = N_sd * (B2 - b2) / (8 * d)
        A_s1 = R_sd1 / (f_yk / gama_s)      # em cm2
        A_s2 = R_sd2 / (f_yk / gama_s)      # em cm2

        A_s1_metro = A_s1 / B2      # em cm2/m
        esp_s1 = (math.pi * pow(bitola_1 / 2, 2)) / A_s1      #em m

        A_s2_metro = A_s2 / B1      # em cm2/m
        esp_s2 = (math.pi * pow(bitola_2 / 2, 2)) / A_s2

        return R_sd1, R_sd2, A_s1, A_s2, A_s1_metro, A_s2_metro, esp_s1, esp_s2


    def armadura_mínima(self, N_sd: float, B1: float, B2: float, b1: float, b2: float, d: float, bitola_1: float, bitola_2: float, f_ck: float, f_yk: float = 50, gama_c: float = 1.4, gama_s: float = 1.15) -> tuple[float, ...]:
        """Cálculo da armadura
        Args:
            N_sd (float): carga solicitante de cálculo.
            B1 (float): lado 1 da sapata em metros.
            B2 (float): lado 2 da sapata em metros.
            b1 (float): lado 1 do pilar em metros.
            b2 (float): lado 2 do pilar em metros.
            d (float): altura útil da sapata em metros.
            bitola_1 (float): diâmetro das barras de aço do lado 1 da sapata em metros.
            bitola_2 (float): diâmetro das barras de aço do lado 2 da sapata em metros.
            f_yk (float): tensão de escoamento do aço característica em kN/cm².
            gama_s (float): coeficiente de ponderação da segurança do aço.
        Returns:
            tuple[float, ...]:
                R_sd1 (),
                R_sd2 (),
                A_s1 (),
                A_s2 ()

        """
        ro_min = 0.035 * ((B1 * B2) * (f_ck / gama_c)) / (f_yk / gama_s)
        area_1 = B2 * h0 + (B2 + b2) / 2 * (h - h0)
        A_s1_min = 0.67 * ro_min * area_1

        return ro_min, area_1, A_s1_min



a = math.pi * pow(16 / 2, 2)
print(a)


