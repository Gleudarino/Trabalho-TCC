import math


class Sapata_Isolada:
    """Funções para cálculo de sapatas isoladas"""

    def carga_vertical_centrada(self, N_gk: float, N_qk: float, N_k: float = 0, N_sap: float = 0, K_maj: float = 0.05, gama_f: float = 1.4) -> tuple[float, float]:
        """Cálculo da carga solicitante de cálculo

        Args:
            N_gk (float): carga característca vertical devida às ações permanentes.
            N_qk (float): carga característca vertical devida às ações variáveis.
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
            balanco_igual (bool): define se os balanços são iguais nas duas direções.
            R (float): razão entre os lados 1 e 2 (A / B), com valores entre 1 e 3.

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
            S_sap = A * B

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

    def altura_da_sapata_rigida(self, A: float, B: float, a: float, b: float) -> tuple[float, ...]:
        """Cálculo da altura da sapata, considerando-a como sapata rígida
        Args:
            A (float): lado 1 da sapata em metros.
            B (float): lado 2 da sapata em metros.
            a (float): lado 1 do pilar em metros.
            b (float): lado 2 do pilar em metros.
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
        H = max((A - a) / 3, (B - b) / 3)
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

    def ancoragem_pilar(self, aco: int = 500):
        """Cálculo da ancoragem
        Args:
            aco (int): resistência do aço estrutural em MPa.
        Returns:
            tuple[float, ...]:
                eta_1 (parâmetro que considera a rugosidade da barra de aço),
                eta_2 (parâmetro que considera a posição da barra na peça),
                eta_3 (parâmetro que considera o diâmetro da barra)
        """

        # resistência de aderência
        if aco == 500:
            eta_1 = 2.25
        else:
            eta_1 = 1.0
        # boa aderência
        n_2 = 1
        # tamanho da bitola
        if bitola < 32:
            n_3 = 1
        else:
            n_3 = (132 - bitola) / 100
        # tensão última de aderência
        f_bd = n_1 * n_2 * n_3 * self.f_ctd
        # comprimento de ancoragem básico
        return arredondar(max(bitola * self.f_yd * 10 / (4 * f_bd), 25 * bitola)/10)



























