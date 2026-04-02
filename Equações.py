import math

'''
Variáveis predefinidas
gama_f = 1.4
gama_c = 1.4
gama_s = 1.15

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
            tuple[float, .float]:
                N_sk (carga solicitante característica).
                N_Sd (carga solicitante de cálculo).
        """
        if G_peso == 0:
            N_sk = G_k + Q_k + 0.1 * G_k
        else:
            N_sk = G_k + Q_k + G_peso

        N_sd = gama_f * N_sk

        return N_sk, N_sd

    def área_da_sapata(self, N_sd: float, N_sk: float, R_dsolo: float = 0, sigma_admsolo: float = 0) -> float:
        if R_dsolo != 0:
            S_sap = N_sd / R_dsolo
        elif sigma_admsolo != 0:
            S_sap = N_sk / sigma_admsolo

        return S_sap

    def dimensões_da_sapata(self, b1: float, b2: float, S_sap: float) -> tuple[float, float]:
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
                h (altura da sapata),
                d (altura útil da sapata),
                h1 (altura da inclinação da parte superior da sapata),
                h0 (altura das faces verticais nas extremidades da sapata),
                alfa (ângulo da superfície inclinada da sapata).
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
        V_base = B1 * B2 * h0
        V_tronco_piramide = h1 * (B1 * B2 + math.sqrt(B1 * B2 * (b1 + 2 * bf) * (b2 + 2 * bf)) + (b1 + 2 * bf) * (b2 + 2 * bf)) / 3
        G_sap = (V_base + V_tronco_piramide) * ro_c
        G_solo = (B1 * B2 * h - (V_base + V_tronco_piramide)) * ro_solo

        return V_base, V_tronco_piramide, G_sap, G_solo








Sapata = Sapata_Isolada()
Sapata.altura_da_sapata_rígida()

