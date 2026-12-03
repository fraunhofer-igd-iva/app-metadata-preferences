import numpy as np

from dataclasses import dataclass
from typing import Tuple
from scipy import stats
from IPython.display import display, HTML


def sig_interpreter(sig_val: float, declined: float = 0.05):
    if sig_val > declined:
        return '❌'
    else:
        return '✅'







###############################################################
#
#
# Chi-Square related stuff
#
#
###############################################################

def _phi_coefficient(a: np.ndarray, b: np.ndarray, chi: float):
    """
    Computes the Phi-Coefficient as described here: https://en.wikipedia.org/wiki/Phi_coefficient

    Computes Effect Size for Chi-Square Tests. Range from -1 to 1, where:
        -1 is perfect disagreement (inversely related)
        0 is no relationship
        1 is perfect agreement

    One can crudly say:
        +/- .1 is a small effect
        +/- .3 is a medium effect
        +/- .5 is a large effect

    :param a: Dataset of test group 1
    :param b: Dataset of test group 2
    :param chi: Chi-Square-Statistic

    :return: Phi coefficient for the given test groups
    """

    return np.sqrt(chi / (a.count() + b.count()))



def _phi_confidence(x1: np.ndarray, x2: np.ndarray, phi: float, sig: float = .95,):
    """
    Computes the Confidence Interval for the Cohen's d effect size on the two given sample sets.

    Computation is from "Statistical Methods for Meta-Analysis", 1985, Hedges, Olkin, P.85 ff

    This method is only valid for a total sample size |x1| + |x2| > 20

    :param x1: Dataset of test group 1
    :param x2:Dataset of test group 2
    :param phi: Effect size
    :param sig: Significance Level, defaults to .95
    :return:
    """
    n1, n2 = x1.size, x2.size

    asymptotic_var = ((n1 + n2) / (n1*n2)) + ((phi**2) / (2*(n1+n2)))
    asymptotic_std = np.sqrt(asymptotic_var)

    c = stats.norm.ppf(sig + ((1-sig)/2))

    return phi - (asymptotic_std * c), phi + (asymptotic_std * c)


@dataclass
class ChiTestResult:
    sample_size_a: int              # Size of Sample Set A
    sample_size_b: int              # Size of Sample Set B

    mean_a: float                   # Mean of Sample Set A
    mean_b: float                   # Mean of Sample Set A

    chi2: float                     # Chi-Square test statistic
    p: float                        # p-value of Chi-Square test
    dof: float                      # degrees of freedom in Chi-Square test
    expected: float

    phi: float                      # Effect Size
    ci: Tuple[float, float]         # Confidence of Effect Size


def chi_square_routine(set_a: np.ndarray, set_b: np.ndarray) -> ChiTestResult:
    """
    Computes the Chi-Square-Test from given sets A and B

    A and B should be arrays, only containing 0 and 1.

    :param set_a: Set A
    :param set_b: Set B
    :return: A `ChiTestResult` containing all necessary test results, such as p-value, effect size, means, ...
    """

    table = np.array([
        [(set_a != 1).sum(), (set_b != 1).sum()],
        [(set_a == 1).sum(), (set_b == 1).sum()]
    ])

    chi = stats.chi2_contingency(table)         # Returns tuple of (chi2, p, dof, expected)
    phi = _phi_coefficient(set_a, set_b, chi[0])
    ci = _phi_confidence(set_a, set_b, phi, sig=.95)

    return ChiTestResult(
        sample_size_a=len(set_a),
        sample_size_b=len(set_b),

        mean_a=set_a.mean(),###
        mean_b=set_b.mean(),

        chi2= chi[0],
        p= chi[1],
        dof= chi[2],
        expected= chi[3],

        phi= phi,
        ci= ci,
    )


def print_chi_square_results(result_dict: dict[str, ChiTestResult], dense = False) -> None:
    """
    Prints the results of Chi-Square-Tests.

    Each entry in the result_dict should contain an expressive key, describing the conducted test.
    The value should be the test result.

    :param result_dict: Test-Result-Dictionary to print
    :return: %
    """
    print(f'{"Chi-Square".ljust(35)} | {"p-Value".ljust(10)} | {"χ² stat".ljust(10)} | {"Effect Size (φ)".ljust(15)} | {"Confidence (.95)".ljust(17)} | {"< .05?".ljust(7)} | {"Direction".ljust(9)}' )
    print(f'{"-"*35}-|-{"-"*10}-|-{"-"*10}-|-{"-"*15}-|-{"-"*17}-|-{"-"*7}-|-{"-"*9}--')

    for key, value in result_dict.items():
        if value.p > .05 and dense:
            continue
        print(f'{key.rjust(35)} | {"{0:.5f}".format(value.p).rjust(10)} | {"{0:.5f}".format(value.chi2).rjust(10)} | {"{0:.5f}".format(value.phi).rjust(15)} | ' , end='')
        print(f'[{"{0:.3f}".format(value.ci[0]).rjust(7)},{"{0:.3f}".format(value.ci[1]).rjust(7)}] | {sig_interpreter(value.p, .05).rjust(3)} {" "*2} | ' , end='')
        print(f'{"{0:.5f}".format(value.mean_a - value.mean_b).rjust(9)}')

    print()
    print('✅ = There is a correlation between the two groups')
    print('❌ = There is no correlation between the two groups')
    print()
    print("Direction: ")
    print("\tPositive: A is higher than B")
    print("\tNegative: B is higher than A")







###############################################################
#
#
# Mann-Whitney-U related stuff
#
#
###############################################################

@dataclass
class MannWhitneyUResult:
    U1: float
    U2: float
    p: float
    z: float
    r: float
    eta_squared: float

@dataclass
class MwuRoutineResult:
    sample_size_a: int
    sample_size_b: int

    mean_a: float
    mean_b: float

    # Normal Distribution?
    shapiro_a: stats._morestats.ShapiroResult
    shapiro_b: stats._morestats.ShapiroResult

    # Significance?
    mwu: MannWhitneyUResult
    ci: Tuple[float, float]
    cohens_d: float

    # Direction
    mwu_less: MannWhitneyUResult
    mwu_greater: MannWhitneyUResult

    ci_less: Tuple[float, float]
    ci_greater: Tuple[float, float]

    cohens_d_less: float
    cohens_d_greater: float


def mann_whitney_u_routine(set_a, set_b):
    return MwuRoutineResult(
        sample_size_a=len(set_a),
        sample_size_b=len(set_b),

        mean_a=set_a.mean(),
        mean_b=set_b.mean(),

        # Normal Distribution?
        shapiro_a=stats.shapiro(set_a),
        shapiro_b=stats.shapiro(set_b),

        # Significance?
        mwu=_mannwhitneyu(set_a, set_b, alternative="two-sided"),
        ci=_cohens_d_confidence(set_a, set_b, .95),
        cohens_d=_cohens_d(set_a, set_b),

        # Direction
        mwu_less=_mannwhitneyu(set_a, set_b, alternative="less"),
        mwu_greater=_mannwhitneyu(set_a, set_b, alternative="greater"),

        ci_less=_cohens_d_confidence(set_b, set_a, sig=.95, tailed=True),
        ci_greater=_cohens_d_confidence(set_a, set_b, sig=.95, tailed=True),

        cohens_d_less=_cohens_d(set_b, set_a),
        cohens_d_greater=_cohens_d(set_a, set_b)
    )


def _cohens_d(x1: np.ndarray, x2: np.ndarray) -> float:
    """
    Computes Cohen's d as described here: https://en.wikipedia.org/wiki/Effect_size#Cohen's_d

    Cohen's d is more stable for larger sample sizes than Pearson r, because Pearson r is more prune to larger
    differences between group sizes. Because of this, Cohen's d is the better alternative here.

    Interpretation of outcome is:
      Effect Size  |   d
    ---------------|---------
       Very Small  |  0.01
           Small   |  0.20
           Medium  |  0.50
            Large  |  0.80
       Very Large  |  1.20
             Huge  |  2.00

    :param x1: Dataset of test group 1
    :param x2: Dataset of test group 2

    :return: cohen's d for the given test groups
    """
    s1, s2 = np.var(x1), np.var(x2)
    n1, n2 = x1.size, x2.size

    s = np.sqrt(((n1 - 1) * s1 + (n2 - 1) * s2) / (n1 + n2 - 2))

    return (x1.mean() - x2.mean()) / s


def _cohens_d_confidence(x1: np.ndarray, x2: np.ndarray, sig: float = .95, tailed: bool = False):
    """
    Computes the Confidence Interval for the Cohen's d effect size on the two given sample sets.

    Computation is from "Statistical Methods for Meta-Analysis", 1985, Hedges, Olkin, P.85 ff

    This method is only valid for a total sample size |x1| + |x2| > 20

    :param x1: Dataset of test group 1
    :param x2:Dataset of test group 2
    :param sig: Significance Level, defaults to .95
    :param tailed: True, if single-tail test, otherwise False. Defaults to False.
    :return:
    """
    n1, n2 = x1.size, x2.size
    d = _cohens_d(x1, x2)
    asymptotic_var = ((n1 + n2) / (n1*n2)) + ((d**2) / (2*(n1+n2)))
    asymptotic_std = np.sqrt(asymptotic_var)

    # two-tailed critical value of the standard normal distribution
    if not tailed:
        c = stats.norm.ppf(sig + ((1-sig)/2))
    else:
        c = stats.norm.ppf(sig)

    return d - (asymptotic_std * c), d + (asymptotic_std * c)


def _get_mwu_z(U, n1, n2, t, continuity=True):
    """
    Helper function for Standardized MWU statistic

    :param U:
    :param n1:
    :param n2:
    :param t:
    :param continuity:
    :return:
    """
    # Follows mannwhitneyu [2]
    mu = n1 * n2 / 2
    n = n1 + n2

    # Tie correction according to [2], "Normal approximation and tie correction"
    # "A more computationally-efficient form..."
    tie_term = (t**3 - t).sum(axis=-1)
    s = np.sqrt(n1*n2/12 * ((n + 1) - tie_term/(n*(n-1))))

    numerator = U - mu

    # Continuity correction.
    # Because SF is always used to calculate the p-value, we can always
    # _subtract_ 0.5 for the continuity correction. This always increases the
    # p-value to account for the rest of the probability mass _at_ q = U.
    if continuity:
        numerator -= 0.5

    # no problem evaluating the norm SF at an infinity
    with np.errstate(divide='ignore', invalid='ignore'):
        z = numerator / s
    return z


def _mannwhitneyu(x, y, use_continuity=True, alternative="two-sided",  axis=0, method="auto") -> MannWhitneyUResult:
    """
    Stolen and optimized from scipy.
    For documentation, see here:
        https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html


    :param x:
    :param y:
    :param use_continuity:
    :param alternative:
    :param axis:
    :param method: Does nothing here!
    :return:
    """
    x, y, use_continuity, alternative, axis_int, method = (stats._mannwhitneyu._mwu_input_validation(x, y, use_continuity, alternative, axis, method))

    x, y, xy = stats._mannwhitneyu._broadcast_concatenate(x, y, axis)

    n1, n2 = x.shape[-1], y.shape[-1]

    # Follows [2]
    ranks, t = stats._mannwhitneyu._rankdata(xy, 'average', return_ties=True)  # method 2, step 1
    R1 = ranks[..., :n1].sum(axis=-1)                      # method 2, step 2
    U1 = R1 - n1*(n1+1)/2                                  # method 2, step 3
    U2 = n1 * n2 - U1                                      # as U1 + U2 = n1 * n2

    if alternative == "greater":
        U, f = U1, 1  # U is the statistic to use for p-value, f is a factor
    elif alternative == "less":
        U, f = U2, 1  # Due to symmetry, use SF of U2 rather than CDF of U1
    else:
        U, f = np.maximum(U1, U2), 2  # multiply SF by two for two-sided test

    z = _get_mwu_z(U, n1, n2, t, continuity=use_continuity)
    p = stats.norm.sf(z) * f

    # Ensure that test statistic is not greater than 1
    # This could happen for exact test when U = m*n/2
    p = np.clip(p, 0, 1)

    real_z =  _get_mwu_z(np.minimum(U1, U2), n1, n2, t, continuity=use_continuity)
    if alternative == "greater":
        real_z =  _get_mwu_z(U1, n1, n2, t, continuity=use_continuity)
    if alternative == "less":
        real_z =  _get_mwu_z(U2, n1, n2, t, continuity=use_continuity)

    r = np.abs(real_z) / np.sqrt(n1 + n2)
    eta_squared = (real_z ** 2) / (n1 + n2)

    return MannWhitneyUResult(
        U1=U1,
        U2=U2,
        p=p,
        z=real_z,
        r=r,
        eta_squared=eta_squared
    )


def print_mwu_results(result_dict: dict):
    print(f'{"Is normal distribution?".ljust(45)} | {"Statistics".ljust(12)} | {"p-Value".ljust(10)} | {"< .05?".ljust(6)}' )
    print(f'{"-"*45}-|-{"-"*12}-|-{"-"*10}-|-{"-"*6}--')

    for key, value in result_dict.items():
        print(f'{key.rjust(35)} {"Dist. A".rjust(9)} | {"{0:.5f}".format(value.shapiro_a.statistic).rjust(12)} | {"{0:.5f}".format(value.shapiro_a.pvalue).rjust(10)} | {sig_interpreter(value.shapiro_a.pvalue).rjust(3)}')
        print(f'{" "*35} {"Dist. B".rjust(9)} | {"{0:.5f}".format(value.shapiro_b.statistic).rjust(12)} | {"{0:.5f}".format(value.shapiro_b.pvalue).rjust(10)} | {sig_interpreter(value.shapiro_b.pvalue).rjust(3)}')
        print(f'{"-"*45}-|-{"-"*12}-|-{"-"*10}-|-{"-"*6}--')

    print()
    print('❌ = normal distribution')
    print('✅ = no normal distribution')
    print('\n\n\n')

    display(HTML('<br><br><br>'))

    print(f'{"Is significant?".ljust(31)} | {"Statistics (U1)".ljust(15)} | {"Statistics (U2)".ljust(15)} | {"Statistics (U)".ljust(15)} | {"p-Value".ljust(10)} | {"z-value".ljust(15)} | {"d".ljust(15)} | {"eta²".ljust(17)} | {"< .05?".ljust(7)}' )
    print(f'{"-"*31}-|-{"-"*15}-|-{"-"*15}-|-{"-"*15}-|-{"-"*10}-|-{"-"*15}-|-{"-"*15}-|-{"-"*17}-|-{"-"*7}--')

    for key, value in result_dict.items():
        print(f'{key.rjust(31)} | {"{0:.3f}".format(value.mwu.U1).rjust(15)} | {"{0:.3f}".format(value.mwu.U2).rjust(15)} | '
              f'{"{0:.3f}".format(min(value.mwu.U1, value.mwu.U2)).rjust(15)} | '
              f'{"{0:.5f}".format(value.mwu.p).rjust(10)} | {"{0:.5f}".format(value.mwu.z).rjust(15)} | {"{0:.5f}".format(value.cohens_d).rjust(15)} | ' , end='')
        print(f'{"{0:.5f}".format(value.mwu.eta_squared).rjust(17)} | {sig_interpreter(value.mwu.p).rjust(3)}')

    print()
    print('✅ = There is a significant difference between Distribution A and Distribution B')
    print('❌ = There is no significant difference between Distribution A and Distribution B')
    print('\n\n\n')

    display(HTML('<br><br><br>'))

    print(f'{"Direction?".ljust(43)} | {"Statistics (U1)".ljust(15)} | {"Statistics (U2)".ljust(15)} | {"Statistics (U)".ljust(15)} | {"p-Value".ljust(10)} | {"z-value".ljust(15)} | {"d".ljust(15)} | {"eta²".ljust(17)} | {"< .05?".ljust(7)}' )
    print(f'{"-"*43}-|-{"-"*15}-|-{"-"*15}-|-{"-"*15}-|-{"-"*10}-|-{"-"*15}-|-{"-"*15}-|-{"-"*17}-|-{"-"*8}--')

    for key, value in result_dict.items():
        print(f'{key.rjust(33)} {"Less".rjust(9)} | {"{0:.3f}".format(value.mwu_less.U1).rjust(15)} | {"{0:.3f}".format(value.mwu_less.U2).rjust(15)} | '
              f'{"{0:.3f}".format(min(value.mwu_less.U1, value.mwu_less.U2)).rjust(15)} | '
              f'{"{0:.5f}".format(value.mwu_less.p).rjust(10)} | {"{0:.5f}".format(value.mwu_less.z).rjust(15)} | {"{0:.5f}".format(value.cohens_d_less).rjust(15)} | ', end='')
        print(f'{"{0:.5f}".format(value.mwu_less.eta_squared).rjust(17)} | {sig_interpreter(value.mwu_less.p, .05).rjust(4)}')

        print(f'{"".rjust(33)} {"Greater".rjust(9)} | {"{0:.3f}".format(value.mwu_greater.U1).rjust(15)} | {"{0:.3f}".format(value.mwu_greater.U2).rjust(15)} | '
              f'{"{0:.3f}".format(min(value.mwu_greater.U1, value.mwu_greater.U2)).rjust(15)} | '
              f'{"{0:.5f}".format(value.mwu_greater.p).rjust(10)} | {"{0:.5f}".format(value.mwu_greater.z).rjust(15)} | {"{0:.5f}".format(value.cohens_d_greater).rjust(15)} | ', end='')
        print(f'{"{0:.5f}".format(value.mwu_greater.eta_squared).rjust(17)} | {sig_interpreter(value.mwu_greater.p, .05).rjust(4)}')
        print(f'{"-"*43}-|-{"-"*15}-|-{"-"*15}-|-{"-"*15}-|-{"-"*10}-|-{"-"*15}-|-{"-"*15}-|-{"-"*17}-|-{"-"*8}--')

    print()
    print('✅ = There is a significant difference between Distribution A and Distribution B in this tail')
    print('❌ = There is no significant difference between Distribution A and Distribution B in this tail')
    print()
    print('Less    = The Distribution A has smaller values than the Distribution B')
    print('Greater = The Distribution A has larger values than the Distribution B')
