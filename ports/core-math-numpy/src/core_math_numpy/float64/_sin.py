# Correctly-rounded sine function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary64/sin/sin.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["sin"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(1.1102230246251565e-16), numpy.float64(-1.1102230246251565e-16)],
    shape=(2,),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(0.375), numpy.float64(0.75)], shape=(2,), dtype=numpy.float64
)
_T: typing.Final[
    numpy.ndarray[tuple[typing.Literal[20]], numpy.dtype[numpy.uint64]]
] = _utils.stack_into(
    [
        numpy.uint64(0),
        numpy.uint64(2935890503282001226),
        numpy.uint64(9154082963658192752),
        numpy.uint64(3952090531849364496),
        numpy.uint64(9193070505571053912),
        numpy.uint64(7910884519577875640),
        numpy.uint64(113236205062349959),
        numpy.uint64(4577762542105553359),
        numpy.uint64(13411875259589513505),
        numpy.uint64(4208363204685324176),
        numpy.uint64(5648769086999809661),
        numpy.uint64(2819561105158720014),
        numpy.uint64(14410997638931506691),
        numpy.uint64(18143811452576897863),
        numpy.uint64(15802462262049030765),
        numpy.uint64(15263138777117751947),
        numpy.uint64(6722166367014452318),
        numpy.uint64(14934444879404901562),
        numpy.uint64(11168601535743743810),
        numpy.uint64(1549462648408431338),
    ],
    shape=(20,),
    dtype=numpy.uint64,
)
S1u: typing.Final[
    numpy.ndarray[tuple[typing.Literal[33]], numpy.dtype[_utils.uint128]]
] = _utils.stack_into(
    [
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x00000000000000)),
            numpy.array(numpy.uint64(0x00000000000000)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xC8FB2F886EC09F3)),
            numpy.array(numpy.uint64(0x76A17954B2B7C517)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x1917A6BC29B42BE1)),
            numpy.array(numpy.uint64(0xD8E72D912977EE71)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x259020DD1CC27444)),
            numpy.array(numpy.uint64(0xC002A2684781F080)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x31F17078D34C156C)),
            numpy.array(numpy.uint64(0x9732300393F33614)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x3E33F2F642BE355E)),
            numpy.array(numpy.uint64(0x90887712E9DC9663)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x4A5018BB567C16A2)),
            numpy.array(numpy.uint64(0xD725D3B9ED35FBAA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x563E69D6AC7F73F8)),
            numpy.array(numpy.uint64(0x408FCA9CC277FC1F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x61F78A9ABAA58B46)),
            numpy.array(numpy.uint64(0x98916152CF7EEE1C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x6D744027857300AD)),
            numpy.array(numpy.uint64(0x9B165CBA0C171818)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x78AD74E01BD8EC78)),
            numpy.array(numpy.uint64(0x362474F1A105878F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x839C3CC917FF6CB4)),
            numpy.array(numpy.uint64(0xBFD79717F2880ABF)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x8E39D9CD73464364)),
            numpy.array(numpy.uint64(0xBBA4CFECBFF54867)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x987FBFE70B81A708)),
            numpy.array(numpy.uint64(0x19CEC845AC87A5C6)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xA267992848EEB0C0)),
            numpy.array(numpy.uint64(0x3B5167EE359A234E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xABEB49A46764FD15)),
            numpy.array(numpy.uint64(0x1BECDA8089C1A94C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xB504F333F9DE6484)),
            numpy.array(numpy.uint64(0x597D89B3754ABE9F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xBDAEF913557D76F0)),
            numpy.array(numpy.uint64(0xAC85320F528D6D5D)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xC5E40358A8BA05A7)),
            numpy.array(numpy.uint64(0x43DA25D99267326B)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xCD9F023F9C3A059E)),
            numpy.array(numpy.uint64(0x23AF31DB7179A4AA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xD4DB3148750D1819)),
            numpy.array(numpy.uint64(0xF630E8B6DAC83E69)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xDB941A28CB71EC87)),
            numpy.array(numpy.uint64(0x2C19B63253DA43FC)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xE1C5978C05ED8691)),
            numpy.array(numpy.uint64(0xF4E8A8372F8C5810)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xE76BD7A1E63B9786)),
            numpy.array(numpy.uint64(0x125129529D48A92F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xEC835E79946A3145)),
            numpy.array(numpy.uint64(0x7E610231AC1D6181)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xF1090827B43725FD)),
            numpy.array(numpy.uint64(0x67127DB35B287316)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xF4FA0AB6316ED2EC)),
            numpy.array(numpy.uint64(0x163C5C7F03B718C5)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xF853F7DC9186B952)),
            numpy.array(numpy.uint64(0xC7ADC6B4988891BB)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFB14BE7FBAE58156)),
            numpy.array(numpy.uint64(0x2172A361FD2A722F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFD3AABF84528B50B)),
            numpy.array(numpy.uint64(0xEAE6BD951C1DABBE)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFEC46D1E89292CF0)),
            numpy.array(numpy.uint64(0x41390EFDC726E9EF)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFB10F1BCB6BEF1D)),
            numpy.array(numpy.uint64(0x421E8EDAAF59453E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
            numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
        ),
    ],
    shape=(33,),
    dtype=_utils.uint128,
)
C2u: typing.Final[
    numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[_utils.uint128]]
] = _utils.stack_into(
    [
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
            numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFFFB10B0D19F76)),
            numpy.array(numpy.uint64(0x491A703231E0A12E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFFEC42C3773235)),
            numpy.array(numpy.uint64(0xEC9E2E75CB525F2C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFFD3963882D553)),
            numpy.array(numpy.uint64(0x6276B75B91DE105E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFFB10B10E80E95)),
            numpy.array(numpy.uint64(0x3031437D7ECCB9DF)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFF84A14DFBCC6A)),
            numpy.array(numpy.uint64(0x858425D8B397DEE6)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFF4E58F17465DE)),
            numpy.array(numpy.uint64(0x177338053FD93920)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFF0E31FD699A85)),
            numpy.array(numpy.uint64(0x3A11D60588D8B96E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFEC42C7454926B)),
            numpy.array(numpy.uint64(0x38E310779EDFEC68)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFE7048590FDDF8)),
            numpy.array(numpy.uint64(0xEDD8E1034213F22B)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFE1285AED775D8)),
            numpy.array(numpy.uint64(0x96F351EFC65556CF)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFDAAE47948BAD5)),
            numpy.array(numpy.uint64(0xEA80AEDD6A19710F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFD3964BC6275BA)),
            numpy.array(numpy.uint64(0x69FFF9AE0DEDB047)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFCBE067C84D725)),
            numpy.array(numpy.uint64(0xF3A703B987ECA44A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFC38C9BE717763)),
            numpy.array(numpy.uint64(0x928DB07A0E70BA36)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFBA9AE874B563A)),
            numpy.array(numpy.uint64(0x8D800BED6653DCBA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFB10B4DC96DABB)),
            numpy.array(numpy.uint64(0xB47903F7A19F8EE2)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFFA6DDCC439D30A)),
            numpy.array(numpy.uint64(0xECC7B9244A48EB19)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF9C126447B7424)),
            numpy.array(numpy.uint64(0xFBE18032D0016082)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF90A91640459A1)),
            numpy.array(numpy.uint64(0x90E2D2EAF6DA4D1E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF84A1E29DE8571)),
            numpy.array(numpy.uint64(0x8CC193C5D508E13F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF77FCC9D755F99)),
            numpy.array(numpy.uint64(0x89332D07A713477E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF6AB9CC695B5E8)),
            numpy.array(numpy.uint64(0x9E4938F661AA140C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF5CD8EAD6DBBAB)),
            numpy.array(numpy.uint64(0x66C785E86DFBB75F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF4E5A25A8D095B)),
            numpy.array(numpy.uint64(0x43366DF666FD54FF)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF3F3D7D6E49C49)),
            numpy.array(numpy.uint64(0xDBB49F29FA872A83)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF2F82F2BC6D648)),
            numpy.array(numpy.uint64(0xE08B96133ECCE0BD)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF1F2A862E77D4E)),
            numpy.array(numpy.uint64(0x98A31BCDA3DEF20)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFF0E343865BBB13)),
            numpy.array(numpy.uint64(0x5428ED0647C9E5D1)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFEFCA00A09A1CB3)),
            numpy.array(numpy.uint64(0x807B6E7A4A723DAE)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFEEA6DFBC7A9242)),
            numpy.array(numpy.uint64(0xCCF344C647917821)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFED79E0E5366E63)),
            numpy.array(numpy.uint64(0xF0F7CB05BDE024F1)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFEC4304266865D9)),
            numpy.array(numpy.uint64(0x5657552366961732)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFEB02498C0C8F12)),
            numpy.array(numpy.uint64(0x9195E99FBCA2F10A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE9B7B1228061B6)),
            numpy.array(numpy.uint64(0x191DF31AAA6F7F45)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE8633AF682B627)),
            numpy.array(numpy.uint64(0x3B57790BF77B6B2D)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE704E71533C508)),
            numpy.array(numpy.uint64(0x53AA9423BB0ADC21)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE59CB58C1526B9)),
            numpy.array(numpy.uint64(0x3E71F7D99688082A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE42AA66909D2D2)),
            numpy.array(numpy.uint64(0xBE28FBEC7CFB8A6)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE2AEB9BA561F99)),
            numpy.array(numpy.uint64(0xF1ED54343FE7BE24)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFE128EF8E9FC17A)),
            numpy.array(numpy.uint64(0x7D209F32D42D864E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFDF9947F4EDCA6F)),
            numpy.array(numpy.uint64(0x8E6EE05573D420)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFDDFFC2FCA8A970)),
            numpy.array(numpy.uint64(0x44BD28B8D85B530A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFDC5C60B59A29DC)),
            numpy.array(numpy.uint64(0x75A8951FC304B914)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFDAAF212FED72DB)),
            numpy.array(numpy.uint64(0x4FD8F038449EC436)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFD8F8047C2F06BE)),
            numpy.array(numpy.uint64(0x8C9611F0B1D8F023)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFD7370AAB4CC25E)),
            numpy.array(numpy.uint64(0x8D3CD437DC7FA9D2)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFD56C33CE95DC73)),
            numpy.array(numpy.uint64(0x45BD035EDB0A65F5)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFD3977FF7BAE4E9)),
            numpy.array(numpy.uint64(0x664649B4D541B9C5)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFD1B8EF38CDC433)),
            numpy.array(numpy.uint64(0xC42AAC754BEDCFDE)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFCFD081A441BA99)),
            numpy.array(numpy.uint64(0x1FD552BF146B4A6)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFCDDE374CEB5F7D)),
            numpy.array(numpy.uint64(0x76F487BB853A6989)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFCBE2104600A0A9)),
            numpy.array(numpy.uint64(0x5595CA3F421AE09C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFC9DC0CA318C18B)),
            numpy.array(numpy.uint64(0x11B369083A7A62E5)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFC7CC2C782C5A76)),
            numpy.array(numpy.uint64(0x5C2A6019679E41F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFC5B26FD99557DD)),
            numpy.array(numpy.uint64(0x579207CFE424DCB7)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFC38ED6DC0EF98B)),
            numpy.array(numpy.uint64(0x1C676208AA3BE545)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFC1616194B5D1D3)),
            numpy.array(numpy.uint64(0xBC8D54E81D94F831)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFBF2A101907C4C5)),
            numpy.array(numpy.uint64(0x965827F33D906C7C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFBCE8E27EE40754)),
            numpy.array(numpy.uint64(0xE0AA07FCB29EEF39)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFBA9DD8DC8B1E83)),
            numpy.array(numpy.uint64(0xCCFED60A91097C48)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFB848F3489EDE86)),
            numpy.array(numpy.uint64(0xE907D9A298AB1FEB)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFB5EA31DA2269E5)),
            numpy.array(numpy.uint64(0xBFDFCE09AEA7AC02)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFFB38194A87A3097)),
            numpy.array(numpy.uint64(0xBADFE70A1EF51116)),
        ),
    ],
    shape=(64,),
    dtype=_utils.uint128,
)
S2u: typing.Final[
    numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[_utils.uint128]]
] = _utils.stack_into(
    [
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x00000000000000)),
            numpy.array(numpy.uint64(0x00000000000000)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x3243F655D966C0)),
            numpy.array(numpy.uint64(0xC3B0ABF2B35A62F8)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x6487EABB991CB6)),
            numpy.array(numpy.uint64(0x11AD1D7B5620834A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x96CBDB41258434)),
            numpy.array(numpy.uint64(0xC4A32C4560D01E70)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xC90FC5F66525D2)),
            numpy.array(numpy.uint64(0x57480F7956B64707)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xFB53A8EB3EC385)),
            numpy.array(numpy.uint64(0x328421CF8014D698)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x12D97822F996BC4)),
            numpy.array(numpy.uint64(0xF96857B5AA8F6208)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x15FDB4FD35C8CAA)),
            numpy.array(numpy.uint64(0xD230A30592F25049)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x1921F0FE6700711)),
            numpy.array(numpy.uint64(0xAB967FE6B7A9B037)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x1C462C078BC41B6)),
            numpy.array(numpy.uint64(0x7DB6E69AB68F0D10)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x1F6A65F9A2A3C58)),
            numpy.array(numpy.uint64(0x85CEDE1F0314607B)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x228E9EB5AA3A2D9)),
            numpy.array(numpy.uint64(0x7C11EBC1B33CAFB5)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x25B2D61CA12E05D)),
            numpy.array(numpy.uint64(0xC2DD9C015A46E767)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x28D70C0F863326C)),
            numpy.array(numpy.uint64(0x8E8D6151676AE94D)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x2BFB406F580BC10)),
            numpy.array(numpy.uint64(0x53205A54588F0AB)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x2F1F731D15898F5)),
            numpy.array(numpy.uint64(0x556FEBF4862DA970)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x3243A3F9BD8F08C)),
            numpy.array(numpy.uint64(0xC3C75F41B6CE7AA8)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x3567D2E64F10929)),
            numpy.array(numpy.uint64(0xAD8A2D0C1A9E3A8C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x388BFFC3C915B22)),
            numpy.array(numpy.uint64(0x80C1C97A65CF2291)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x3BB02A732ABA3F0)),
            numpy.array(numpy.uint64(0xA8493BF9C07F7765)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x3ED452D5732F950)),
            numpy.array(numpy.uint64(0x6B5E1380C7E6BDDB)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x41F878CBA1BDC60)),
            numpy.array(numpy.uint64(0xBFEBA221FB9D05BE)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x451C9C36B5C4CC3)),
            numpy.array(numpy.uint64(0xED3C01C030008BB)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x4840BCF7AEBDBBA)),
            numpy.array(numpy.uint64(0xE97857207BC589DA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x4B64DAEF8C3BF4D)),
            numpy.array(numpy.uint64(0xAFC8F71B8EB233EE)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x4E88F5FF4DEE562)),
            numpy.array(numpy.uint64(0x2617B65F5A2A8F5A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x51AD0E07F3A06DF)),
            numpy.array(numpy.uint64(0xF9F89FB65BE2A455)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x54D122EA7D3BACF)),
            numpy.array(numpy.uint64(0x356EF187634A531D)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x57F53487EAC8977)),
            numpy.array(numpy.uint64(0x9FAB71E43D71E2B7)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x5B1942C13C6FF80)),
            numpy.array(numpy.uint64(0xA9F1C1238FD05D5)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x5E3D4D77727C10D)),
            numpy.array(numpy.uint64(0x8CA56CD8D54B97F0)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x6161548B8D59CE2)),
            numpy.array(numpy.uint64(0xA58993A76B3F4FFE)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x648557DE8D99F7E)),
            numpy.array(numpy.uint64(0x4E29CF6E5FED0679)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x67A9575173F263A)),
            numpy.array(numpy.uint64(0xF1FC3EDB7A0F1757)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x6ACD52C5413F26D)),
            numpy.array(numpy.uint64(0x51B86C83422CBAB4)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x6DF14A1AF683C83)),
            numpy.array(numpy.uint64(0x4E68E062EB177E2D)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x71153D3394EC722)),
            numpy.array(numpy.uint64(0x9C28010F1C93A252)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x74392BF01DCF247)),
            numpy.array(numpy.uint64(0x5BCB8FD41CB1096F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x775D163192ACE62)),
            numpy.array(numpy.uint64(0x9AC20C033D7F5CC3)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x7A80FBD8F532F78)),
            numpy.array(numpy.uint64(0xB8654AA824578975)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x7DA4DCC7473C03F)),
            numpy.array(numpy.uint64(0xB00590E675E4E556)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x80C8B8DD8AD153D)),
            numpy.array(numpy.uint64(0x46F0804DAE5F13BA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x83EC8FFCC22BFE5)),
            numpy.array(numpy.uint64(0x1DB725856FF8C284)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x87106205EFB61B6)),
            numpy.array(numpy.uint64(0xA3F67AD05A5BE69E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x8A342EDA160BF5A)),
            numpy.array(numpy.uint64(0xEDE5B1068D174BEA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x8D57F65A37FD3C2)),
            numpy.array(numpy.uint64(0x6AED92D34C17DF54)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x907BB867588E342)),
            numpy.array(numpy.uint64(0x7C8C5732D89E910B)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x939F74E27AF8EB2)),
            numpy.array(numpy.uint64(0xECC93966728E412D)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x96C32BACA2AE68B)),
            numpy.array(numpy.uint64(0x437B2DD49D5FCA3C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x99E6DCA6D357DFF)),
            numpy.array(numpy.uint64(0xF9A60C93317892C4)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0x9D0A87B210D7E1F)),
            numpy.array(numpy.uint64(0x8A318BA775FD7B04)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xA02E2CAF5F4B8EF)),
            numpy.array(numpy.uint64(0x5F3D645E787B94F2)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xA351CB7FC30BC88)),
            numpy.array(numpy.uint64(0x9B56007D16D4AD5A)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xA675640440AE634)),
            numpy.array(numpy.uint64(0xBDCD0D6BB4B9CD3E)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xA998F61DDD0758A)),
            numpy.array(numpy.uint64(0x217954ED6093C44C)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xACBC81AD9D29F88)),
            numpy.array(numpy.uint64(0x55213C653BFB79B7)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xAFE00694866A1B4)),
            numpy.array(numpy.uint64(0x4CD34D2751C2E1DA)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xB30384B39E5D534)),
            numpy.array(numpy.uint64(0x6B7029D39EFD7682)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xB626FBEBEADC1EC)),
            numpy.array(numpy.uint64(0x63A95642F565102F)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xB94A6C1E7203198)),
            numpy.array(numpy.uint64(0xEFB8391D83D6DA18)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xBC6DD52C3A342EB)),
            numpy.array(numpy.uint64(0x5F10BFCA3D646401)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xBF9136F64A17CA4)),
            numpy.array(numpy.uint64(0xF9530F050886D756)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xC2B4915DA89E0B2)),
            numpy.array(numpy.uint64(0x35BFAC0F965612E2)),
        ),
        _utils.uint128_from_high_low(
            numpy.array(numpy.uint64(0xC5D7E4435CFFF45)),
            numpy.array(numpy.uint64(0xC6718C1DFD2AA612)),
        ),
    ],
    shape=(64,),
    dtype=_utils.uint128,
)
U1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[128], typing.Literal[4]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(1.0),
                numpy.float64(0.0),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.024541228522912288),
                numpy.float64(-9.186849012577878e-20),
                numpy.float64(0.9996988186962042),
                numpy.float64(-2.985148640379975e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.049067674327418015),
                numpy.float64(-6.79610372051828e-19),
                numpy.float64(0.9987954562051724),
                numpy.float64(-1.2291693337075465e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.07356456359966743),
                numpy.float64(-2.7784941506273593e-18),
                numpy.float64(0.9972904566786902),
                numpy.float64(9.164769537110173e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0980171403295606),
                numpy.float64(-1.634582362244256e-18),
                numpy.float64(0.9951847266721969),
                numpy.float64(-4.248691367830441e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1224106751992162),
                numpy.float64(2.8354501489965335e-18),
                numpy.float64(0.99247953459871),
                numpy.float64(3.1093055095428906e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.14673047445536175),
                numpy.float64(3.726947147046568e-18),
                numpy.float64(0.989176509964781),
                numpy.float64(-4.098730993704711e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.17096188876030122),
                numpy.float64(9.19199801817591e-18),
                numpy.float64(0.9852776423889412),
                numpy.float64(2.3155637027900207e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.19509032201612828),
                numpy.float64(-7.991079068461731e-18),
                numpy.float64(0.9807852804032304),
                numpy.float64(1.8546939997825006e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2191012401568698),
                numpy.float64(-3.6513812299150776e-19),
                numpy.float64(0.9757021300385286),
                numpy.float64(-2.5572556081259686e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2429801799032639),
                numpy.float64(-8.751431529719663e-18),
                numpy.float64(0.970031253194544),
                numpy.float64(1.8365300348428844e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.26671275747489837),
                numpy.float64(2.0941222578826688e-17),
                numpy.float64(0.9637760657954398),
                numpy.float64(2.646395056122003e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2902846772544624),
                numpy.float64(-1.892797870777425e-17),
                numpy.float64(0.9569403357322088),
                numpy.float64(4.05538698618757e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.31368174039889146),
                numpy.float64(1.4560447299968912e-17),
                numpy.float64(0.9495281805930367),
                numpy.float64(-7.55441519280433e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.33688985339222005),
                numpy.float64(-4.200094003347509e-19),
                numpy.float64(0.9415440651830208),
                numpy.float64(-2.789637954769834e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.35989503653498817),
                numpy.float64(-1.7601687123839282e-17),
                numpy.float64(0.9329927988347388),
                numpy.float64(4.2041415555384355e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.3826834323650898),
                numpy.float64(-1.0050772696461588e-17),
                numpy.float64(0.9238795325112867),
                numpy.float64(1.7645047084336677e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.40524131400498986),
                numpy.float64(9.911140194289988e-18),
                numpy.float64(0.9142097557035307),
                numpy.float64(-3.631618252781442e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4275550934302821),
                numpy.float64(9.411189816295473e-18),
                numpy.float64(0.9039892931234433),
                numpy.float64(-6.609754468748431e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4496113296546066),
                numpy.float64(4.883192423203524e-18),
                numpy.float64(0.8932243011955153),
                numpy.float64(-4.116123915190891e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.47139673682599764),
                numpy.float64(6.516678136069013e-18),
                numpy.float64(0.881921264348355),
                numpy.float64(-1.9843248405890562e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49289819222978404),
                numpy.float64(-1.0257831676562186e-18),
                numpy.float64(0.8700869911087115),
                numpy.float64(-4.188851086854997e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5141027441932218),
                numpy.float64(-4.5712707523615624e-17),
                numpy.float64(0.8577286100002721),
                numpy.float64(-4.818344793633662e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5349976198870973),
                numpy.float64(-5.3683132708358134e-17),
                numpy.float64(0.8448535652497071),
                numpy.float64(-4.363136029687964e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5555702330196022),
                numpy.float64(4.709410940561677e-17),
                numpy.float64(0.8314696123025452),
                numpy.float64(1.4073856984728024e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5758081914178453),
                numpy.float64(-3.7909495458942734e-17),
                numpy.float64(0.8175848131515837),
                numpy.float64(-1.4883149812426772e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5956993044924334),
                numpy.float64(-1.3438641936579467e-17),
                numpy.float64(0.8032075314806449),
                numpy.float64(-3.306060980481491e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6152315905806268),
                numpy.float64(2.623141776726695e-17),
                numpy.float64(0.7883464276266062),
                numpy.float64(3.439699315405971e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6343932841636455),
                numpy.float64(1.0420901929280035e-17),
                numpy.float64(0.773010453362737),
                numpy.float64(-3.256590703364977e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6531728429537768),
                numpy.float64(8.569564206002624e-18),
                numpy.float64(0.7572088465064846),
                numpy.float64(-1.9909098777335502e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6715589548470184),
                numpy.float64(-4.048903774929669e-17),
                numpy.float64(0.7409511253549591),
                numpy.float64(-1.4708616952297345e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6895405447370669),
                numpy.float64(-1.588932329480679e-17),
                numpy.float64(0.7242470829514669),
                numpy.float64(2.9198471334403004e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7071067811865476),
                numpy.float64(-4.833646656726457e-17),
                numpy.float64(0.7071067811865476),
                numpy.float64(-4.833646656726457e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7242470829514669),
                numpy.float64(2.9198471334403004e-17),
                numpy.float64(0.6895405447370669),
                numpy.float64(-1.588932329480679e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7409511253549591),
                numpy.float64(-1.4708616952297345e-17),
                numpy.float64(0.6715589548470184),
                numpy.float64(-4.048903774929669e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7572088465064846),
                numpy.float64(-1.9909098777335502e-17),
                numpy.float64(0.6531728429537768),
                numpy.float64(8.569564206002624e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.773010453362737),
                numpy.float64(-3.256590703364977e-17),
                numpy.float64(0.6343932841636455),
                numpy.float64(1.0420901929280035e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7883464276266062),
                numpy.float64(3.439699315405971e-17),
                numpy.float64(0.6152315905806268),
                numpy.float64(2.623141776726695e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8032075314806449),
                numpy.float64(-3.306060980481491e-17),
                numpy.float64(0.5956993044924334),
                numpy.float64(-1.3438641936579467e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8175848131515837),
                numpy.float64(-1.4883149812426772e-17),
                numpy.float64(0.5758081914178453),
                numpy.float64(-3.7909495458942734e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8314696123025452),
                numpy.float64(1.4073856984728024e-18),
                numpy.float64(0.5555702330196022),
                numpy.float64(4.709410940561677e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8448535652497071),
                numpy.float64(-4.363136029687964e-17),
                numpy.float64(0.5349976198870973),
                numpy.float64(-5.3683132708358134e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8577286100002721),
                numpy.float64(-4.818344793633662e-17),
                numpy.float64(0.5141027441932218),
                numpy.float64(-4.5712707523615624e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8700869911087115),
                numpy.float64(-4.188851086854997e-17),
                numpy.float64(0.49289819222978404),
                numpy.float64(-1.0257831676562186e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.881921264348355),
                numpy.float64(-1.9843248405890562e-17),
                numpy.float64(0.47139673682599764),
                numpy.float64(6.516678136069013e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8932243011955153),
                numpy.float64(-4.116123915190891e-18),
                numpy.float64(0.4496113296546066),
                numpy.float64(4.883192423203524e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9039892931234433),
                numpy.float64(-6.609754468748431e-18),
                numpy.float64(0.4275550934302821),
                numpy.float64(9.411189816295473e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9142097557035307),
                numpy.float64(-3.631618252781442e-17),
                numpy.float64(0.40524131400498986),
                numpy.float64(9.911140194289988e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9238795325112867),
                numpy.float64(1.7645047084336677e-17),
                numpy.float64(0.3826834323650898),
                numpy.float64(-1.0050772696461588e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9329927988347388),
                numpy.float64(4.2041415555384355e-17),
                numpy.float64(0.35989503653498817),
                numpy.float64(-1.7601687123839282e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9415440651830208),
                numpy.float64(-2.789637954769834e-17),
                numpy.float64(0.33688985339222005),
                numpy.float64(-4.200094003347509e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9495281805930367),
                numpy.float64(-7.55441519280433e-18),
                numpy.float64(0.31368174039889146),
                numpy.float64(1.4560447299968912e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9569403357322088),
                numpy.float64(4.05538698618757e-17),
                numpy.float64(0.2902846772544624),
                numpy.float64(-1.892797870777425e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9637760657954398),
                numpy.float64(2.646395056122003e-17),
                numpy.float64(0.26671275747489837),
                numpy.float64(2.0941222578826688e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.970031253194544),
                numpy.float64(1.8365300348428844e-17),
                numpy.float64(0.2429801799032639),
                numpy.float64(-8.751431529719663e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9757021300385286),
                numpy.float64(-2.5572556081259686e-17),
                numpy.float64(0.2191012401568698),
                numpy.float64(-3.6513812299150776e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9807852804032304),
                numpy.float64(1.8546939997825006e-17),
                numpy.float64(0.19509032201612828),
                numpy.float64(-7.991079068461731e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9852776423889412),
                numpy.float64(2.3155637027900207e-17),
                numpy.float64(0.17096188876030122),
                numpy.float64(9.19199801817591e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.989176509964781),
                numpy.float64(-4.098730993704711e-17),
                numpy.float64(0.14673047445536175),
                numpy.float64(3.726947147046568e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.99247953459871),
                numpy.float64(3.1093055095428906e-17),
                numpy.float64(0.1224106751992162),
                numpy.float64(2.8354501489965335e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9951847266721969),
                numpy.float64(-4.248691367830441e-17),
                numpy.float64(0.0980171403295606),
                numpy.float64(-1.634582362244256e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9972904566786902),
                numpy.float64(9.164769537110173e-18),
                numpy.float64(0.07356456359966743),
                numpy.float64(-2.7784941506273593e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9987954562051724),
                numpy.float64(-1.2291693337075465e-17),
                numpy.float64(0.049067674327418015),
                numpy.float64(-6.79610372051828e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9996988186962042),
                numpy.float64(-2.985148640379975e-17),
                numpy.float64(0.024541228522912288),
                numpy.float64(-9.186849012577878e-20),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9996988186962042),
                numpy.float64(-2.985148640379975e-17),
                numpy.float64(-0.024541228522912288),
                numpy.float64(9.186849012577878e-20),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9987954562051724),
                numpy.float64(-1.2291693337075465e-17),
                numpy.float64(-0.049067674327418015),
                numpy.float64(6.79610372051828e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9972904566786902),
                numpy.float64(9.164769537110173e-18),
                numpy.float64(-0.07356456359966743),
                numpy.float64(2.7784941506273593e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9951847266721969),
                numpy.float64(-4.248691367830441e-17),
                numpy.float64(-0.0980171403295606),
                numpy.float64(1.634582362244256e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.99247953459871),
                numpy.float64(3.1093055095428906e-17),
                numpy.float64(-0.1224106751992162),
                numpy.float64(-2.8354501489965335e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.989176509964781),
                numpy.float64(-4.098730993704711e-17),
                numpy.float64(-0.14673047445536175),
                numpy.float64(-3.726947147046568e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9852776423889412),
                numpy.float64(2.3155637027900207e-17),
                numpy.float64(-0.17096188876030122),
                numpy.float64(-9.19199801817591e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9807852804032304),
                numpy.float64(1.8546939997825006e-17),
                numpy.float64(-0.19509032201612828),
                numpy.float64(7.991079068461731e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9757021300385286),
                numpy.float64(-2.5572556081259686e-17),
                numpy.float64(-0.2191012401568698),
                numpy.float64(3.6513812299150776e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.970031253194544),
                numpy.float64(1.8365300348428844e-17),
                numpy.float64(-0.2429801799032639),
                numpy.float64(8.751431529719663e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9637760657954398),
                numpy.float64(2.646395056122003e-17),
                numpy.float64(-0.26671275747489837),
                numpy.float64(-2.0941222578826688e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9569403357322088),
                numpy.float64(4.05538698618757e-17),
                numpy.float64(-0.2902846772544624),
                numpy.float64(1.892797870777425e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9495281805930367),
                numpy.float64(-7.55441519280433e-18),
                numpy.float64(-0.31368174039889146),
                numpy.float64(-1.4560447299968912e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9415440651830208),
                numpy.float64(-2.789637954769834e-17),
                numpy.float64(-0.33688985339222005),
                numpy.float64(4.200094003347509e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9329927988347388),
                numpy.float64(4.2041415555384355e-17),
                numpy.float64(-0.35989503653498817),
                numpy.float64(1.7601687123839282e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9238795325112867),
                numpy.float64(1.7645047084336677e-17),
                numpy.float64(-0.3826834323650898),
                numpy.float64(1.0050772696461588e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9142097557035307),
                numpy.float64(-3.631618252781442e-17),
                numpy.float64(-0.40524131400498986),
                numpy.float64(-9.911140194289988e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9039892931234433),
                numpy.float64(-6.609754468748431e-18),
                numpy.float64(-0.4275550934302821),
                numpy.float64(-9.411189816295473e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8932243011955153),
                numpy.float64(-4.116123915190891e-18),
                numpy.float64(-0.4496113296546066),
                numpy.float64(-4.883192423203524e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.881921264348355),
                numpy.float64(-1.9843248405890562e-17),
                numpy.float64(-0.47139673682599764),
                numpy.float64(-6.516678136069013e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8700869911087115),
                numpy.float64(-4.188851086854997e-17),
                numpy.float64(-0.49289819222978404),
                numpy.float64(1.0257831676562186e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8577286100002721),
                numpy.float64(-4.818344793633662e-17),
                numpy.float64(-0.5141027441932218),
                numpy.float64(4.5712707523615624e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8448535652497071),
                numpy.float64(-4.363136029687964e-17),
                numpy.float64(-0.5349976198870973),
                numpy.float64(5.3683132708358134e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8314696123025452),
                numpy.float64(1.4073856984728024e-18),
                numpy.float64(-0.5555702330196022),
                numpy.float64(-4.709410940561677e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8175848131515837),
                numpy.float64(-1.4883149812426772e-17),
                numpy.float64(-0.5758081914178453),
                numpy.float64(3.7909495458942734e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8032075314806449),
                numpy.float64(-3.306060980481491e-17),
                numpy.float64(-0.5956993044924334),
                numpy.float64(1.3438641936579467e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7883464276266062),
                numpy.float64(3.439699315405971e-17),
                numpy.float64(-0.6152315905806268),
                numpy.float64(-2.623141776726695e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.773010453362737),
                numpy.float64(-3.256590703364977e-17),
                numpy.float64(-0.6343932841636455),
                numpy.float64(-1.0420901929280035e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7572088465064846),
                numpy.float64(-1.9909098777335502e-17),
                numpy.float64(-0.6531728429537768),
                numpy.float64(-8.569564206002624e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7409511253549591),
                numpy.float64(-1.4708616952297345e-17),
                numpy.float64(-0.6715589548470184),
                numpy.float64(4.048903774929669e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7242470829514669),
                numpy.float64(2.9198471334403004e-17),
                numpy.float64(-0.6895405447370669),
                numpy.float64(1.588932329480679e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7071067811865476),
                numpy.float64(-4.833646656726457e-17),
                numpy.float64(-0.7071067811865476),
                numpy.float64(4.833646656726457e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6895405447370669),
                numpy.float64(-1.588932329480679e-17),
                numpy.float64(-0.7242470829514669),
                numpy.float64(-2.9198471334403004e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6715589548470184),
                numpy.float64(-4.048903774929669e-17),
                numpy.float64(-0.7409511253549591),
                numpy.float64(1.4708616952297345e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6531728429537768),
                numpy.float64(8.569564206002624e-18),
                numpy.float64(-0.7572088465064846),
                numpy.float64(1.9909098777335502e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6343932841636455),
                numpy.float64(1.0420901929280035e-17),
                numpy.float64(-0.773010453362737),
                numpy.float64(3.256590703364977e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6152315905806268),
                numpy.float64(2.623141776726695e-17),
                numpy.float64(-0.7883464276266062),
                numpy.float64(-3.439699315405971e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5956993044924334),
                numpy.float64(-1.3438641936579467e-17),
                numpy.float64(-0.8032075314806449),
                numpy.float64(3.306060980481491e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5758081914178453),
                numpy.float64(-3.7909495458942734e-17),
                numpy.float64(-0.8175848131515837),
                numpy.float64(1.4883149812426772e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5555702330196022),
                numpy.float64(4.709410940561677e-17),
                numpy.float64(-0.8314696123025452),
                numpy.float64(-1.4073856984728024e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5349976198870973),
                numpy.float64(-5.3683132708358134e-17),
                numpy.float64(-0.8448535652497071),
                numpy.float64(4.363136029687964e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5141027441932218),
                numpy.float64(-4.5712707523615624e-17),
                numpy.float64(-0.8577286100002721),
                numpy.float64(4.818344793633662e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49289819222978404),
                numpy.float64(-1.0257831676562186e-18),
                numpy.float64(-0.8700869911087115),
                numpy.float64(4.188851086854997e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.47139673682599764),
                numpy.float64(6.516678136069013e-18),
                numpy.float64(-0.881921264348355),
                numpy.float64(1.9843248405890562e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4496113296546066),
                numpy.float64(4.883192423203524e-18),
                numpy.float64(-0.8932243011955153),
                numpy.float64(4.116123915190891e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4275550934302821),
                numpy.float64(9.411189816295473e-18),
                numpy.float64(-0.9039892931234433),
                numpy.float64(6.609754468748431e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.40524131400498986),
                numpy.float64(9.911140194289988e-18),
                numpy.float64(-0.9142097557035307),
                numpy.float64(3.631618252781442e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.3826834323650898),
                numpy.float64(-1.0050772696461588e-17),
                numpy.float64(-0.9238795325112867),
                numpy.float64(-1.7645047084336677e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.35989503653498817),
                numpy.float64(-1.7601687123839282e-17),
                numpy.float64(-0.9329927988347388),
                numpy.float64(-4.2041415555384355e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.33688985339222005),
                numpy.float64(-4.200094003347509e-19),
                numpy.float64(-0.9415440651830208),
                numpy.float64(2.789637954769834e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.31368174039889146),
                numpy.float64(1.4560447299968912e-17),
                numpy.float64(-0.9495281805930367),
                numpy.float64(7.55441519280433e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2902846772544624),
                numpy.float64(-1.892797870777425e-17),
                numpy.float64(-0.9569403357322088),
                numpy.float64(-4.05538698618757e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.26671275747489837),
                numpy.float64(2.0941222578826688e-17),
                numpy.float64(-0.9637760657954398),
                numpy.float64(-2.646395056122003e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2429801799032639),
                numpy.float64(-8.751431529719663e-18),
                numpy.float64(-0.970031253194544),
                numpy.float64(-1.8365300348428844e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2191012401568698),
                numpy.float64(-3.6513812299150776e-19),
                numpy.float64(-0.9757021300385286),
                numpy.float64(2.5572556081259686e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.19509032201612828),
                numpy.float64(-7.991079068461731e-18),
                numpy.float64(-0.9807852804032304),
                numpy.float64(-1.8546939997825006e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.17096188876030122),
                numpy.float64(9.19199801817591e-18),
                numpy.float64(-0.9852776423889412),
                numpy.float64(-2.3155637027900207e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.14673047445536175),
                numpy.float64(3.726947147046568e-18),
                numpy.float64(-0.989176509964781),
                numpy.float64(4.098730993704711e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1224106751992162),
                numpy.float64(2.8354501489965335e-18),
                numpy.float64(-0.99247953459871),
                numpy.float64(-3.1093055095428906e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0980171403295606),
                numpy.float64(-1.634582362244256e-18),
                numpy.float64(-0.9951847266721969),
                numpy.float64(4.248691367830441e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.07356456359966743),
                numpy.float64(-2.7784941506273593e-18),
                numpy.float64(-0.9972904566786902),
                numpy.float64(-9.164769537110173e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.049067674327418015),
                numpy.float64(-6.79610372051828e-19),
                numpy.float64(-0.9987954562051724),
                numpy.float64(1.2291693337075465e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.024541228522912288),
                numpy.float64(-9.186849012577878e-20),
                numpy.float64(-0.9996988186962042),
                numpy.float64(2.985148640379975e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        128,
        4,
    ),
    dtype=numpy.float64,
)
U2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[128], typing.Literal[4]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(1.0),
                numpy.float64(0.0),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00019174759731070332),
                numpy.float64(-1.119359730219912e-20),
                numpy.float64(0.9999999816164293),
                numpy.float64(-4.044406916806987e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00038349518757139556),
                numpy.float64(2.5865284466133177e-20),
                numpy.float64(0.9999999264657179),
                numpy.float64(-4.0976445165762006e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0005752427637320661),
                numpy.float64(-1.5042992273952864e-20),
                numpy.float64(0.9999998345478677),
                numpy.float64(2.773543428760111e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0007669903187427045),
                numpy.float64(4.143899556056848e-20),
                numpy.float64(0.9999997058628822),
                numpy.float64(-7.465514769641597e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0009587378455533015),
                numpy.float64(-4.43274997686292e-20),
                numpy.float64(0.9999995404107661),
                numpy.float64(3.288536551445325e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0011504853371138485),
                numpy.float64(-1.7247398167388522e-20),
                numpy.float64(0.9999993381915255),
                numpy.float64(1.4740486071056625e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0013422327863743383),
                numpy.float64(4.7514692846504566e-20),
                numpy.float64(0.9999990992051678),
                numpy.float64(4.565129956122113e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0015339801862847657),
                numpy.float64(-1.0467712971596958e-19),
                numpy.float64(0.9999988234517019),
                numpy.float64(3.067881716126108e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0017257275297951264),
                numpy.float64(1.79979138332162e-21),
                numpy.float64(0.9999985109311378),
                numpy.float64(5.460192883119103e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.001917474809855419),
                numpy.float64(9.73116831274047e-20),
                numpy.float64(0.999998161643487),
                numpy.float64(2.518604834205904e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0021092220194156444),
                numpy.float64(-1.4014237950993854e-19),
                numpy.float64(0.9999977755887623),
                numpy.float64(5.3577747821761324e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0023009691514258054),
                numpy.float64(-1.7520084659445056e-19),
                numpy.float64(0.9999973527669782),
                numpy.float64(-3.711307390064785e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.002492716198835908),
                numpy.float64(-9.065494103337795e-20),
                numpy.float64(0.9999968931781499),
                numpy.float64(-2.201582358206929e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0026844631545959617),
                numpy.float64(1.0544033375962113e-19),
                numpy.float64(0.9999963968222944),
                numpy.float64(1.0224664131394512e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0028762100116559793),
                numpy.float64(-1.283875351473137e-19),
                numpy.float64(0.9999958636994299),
                numpy.float64(-9.48558719061876e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.003067956762965976),
                numpy.float64(1.2690279085455925e-19),
                numpy.float64(0.9999952938095762),
                numpy.float64(-1.966806428532219e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.003259703401475973),
                numpy.float64(4.0627301618018584e-20),
                numpy.float64(0.9999946871527541),
                numpy.float64(-5.0317089809394365e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0034514499201359944),
                numpy.float64(-1.0633053909313758e-19),
                numpy.float64(0.9999940437289858),
                numpy.float64(-8.559878039818628e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.003643196311896068),
                numpy.float64(3.664505562947611e-20),
                numpy.float64(0.9999933635382952),
                numpy.float64(2.6795188825298042e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.003834942569706228),
                numpy.float64(-1.5193311694351685e-19),
                numpy.float64(0.9999926465807072),
                numpy.float64(-4.9736606561458984e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.004026688686516512),
                numpy.float64(1.6195621844578252e-19),
                numpy.float64(0.999991892856248),
                numpy.float64(3.978857355189512e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.004218434655276964),
                numpy.float64(-3.7607806432777145e-19),
                numpy.float64(0.9999911023649456),
                numpy.float64(3.0044281937901997e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0044101804689376314),
                numpy.float64(1.5453768612871683e-19),
                numpy.float64(0.9999902751068289),
                numpy.float64(8.31507742379806e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0046019261204485705),
                numpy.float64(2.6965454565249836e-19),
                numpy.float64(0.9999894110819284),
                numpy.float64(-2.95937535626251e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.004793671602759841),
                numpy.float64(1.1009691462753513e-19),
                numpy.float64(0.9999885102902757),
                numpy.float64(4.2687289625719894e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0049854169088215106),
                numpy.float64(-3.385483602385284e-20),
                numpy.float64(0.9999875727319041),
                numpy.float64(3.8001543996690333e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005177162031583651),
                numpy.float64(-3.3062020958888796e-19),
                numpy.float64(0.999986598406848),
                numpy.float64(1.0776477520898826e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005368906963996343),
                numpy.float64(-2.807511905936385e-19),
                numpy.float64(0.9999855873151432),
                numpy.float64(3.497781679400427e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005560651699009674),
                numpy.float64(-1.924503135859936e-19),
                numpy.float64(0.999984539456827),
                numpy.float64(-1.793637500303546e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005752396229573737),
                numpy.float64(-5.500377527213146e-20),
                numpy.float64(0.9999834548319377),
                numpy.float64(-3.492785507060668e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005944140548638634),
                numpy.float64(-1.4693828947872935e-19),
                numpy.float64(0.9999823334405153),
                numpy.float64(5.553475103367759e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006135884649154475),
                numpy.float64(9.054525748247493e-20),
                numpy.float64(0.9999811752826011),
                numpy.float64(3.3568103522895585e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006327628524071378),
                numpy.float64(-2.8930908641286304e-19),
                numpy.float64(0.9999799803582377),
                numpy.float64(-1.2923057759356727e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006519372166339468),
                numpy.float64(-1.0161361649987945e-20),
                numpy.float64(0.9999787486674688),
                numpy.float64(-1.8884175886587334e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006711115568908879),
                numpy.float64(3.4981933321126623e-19),
                numpy.float64(0.9999774802103399),
                numpy.float64(-3.055823728296546e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006902858724729756),
                numpy.float64(3.5188172334166856e-19),
                numpy.float64(0.9999761749868976),
                numpy.float64(-2.813889038443065e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00709460162675225),
                numpy.float64(-4.410456055913498e-20),
                numpy.float64(0.9999748329971898),
                numpy.float64(1.6074079715076766e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.007286344267926522),
                numpy.float64(-2.204462340246159e-19),
                numpy.float64(0.9999734542412659),
                numpy.float64(3.8281436353859365e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.007478086641202745),
                numpy.float64(-3.771474296505765e-19),
                numpy.float64(0.9999720387191767),
                numpy.float64(-5.795020367155283e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.007669828739531098),
                numpy.float64(-4.0534590657969605e-19),
                numpy.float64(0.9999705864309741),
                numpy.float64(-2.9892014955437535e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.007861570555861773),
                numpy.float64(-4.954730981135466e-19),
                numpy.float64(0.9999690973767116),
                numpy.float64(-3.925131498676209e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008053312083144972),
                numpy.float64(-1.0691055028568329e-20),
                numpy.float64(0.9999675715564438),
                numpy.float64(-1.9599391878833586e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008245053314330907),
                numpy.float64(-6.971384600449217e-19),
                numpy.float64(0.9999660089702269),
                numpy.float64(-4.8171736291137565e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0084367942423698),
                numpy.float64(-3.5319791516383735e-19),
                numpy.float64(0.9999644096181183),
                numpy.float64(3.9351986624151286e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008628534860211886),
                numpy.float64(4.908103008979821e-19),
                numpy.float64(0.9999627735001769),
                numpy.float64(-1.728798989242421e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.008820275160807411),
                numpy.float64(5.665514453569473e-19),
                numpy.float64(0.9999611006164628),
                numpy.float64(-1.4755276547944313e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.009012015137106633),
                numpy.float64(-1.3840089531991405e-19),
                numpy.float64(0.9999593909670375),
                numpy.float64(4.7746645486440834e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00920375478205982),
                numpy.float64(-1.2136591693535934e-19),
                numpy.float64(0.9999576445519639),
                numpy.float64(-3.152783686664729e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.009395494088617251),
                numpy.float64(4.25195900572951e-19),
                numpy.float64(0.9999558613713061),
                numpy.float64(9.265035041397317e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.009587233049729225),
                numpy.float64(-1.2711920470013776e-19),
                numpy.float64(0.9999540414251298),
                numpy.float64(7.377611041521339e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.009778971658346043),
                numpy.float64(6.20709696019498e-19),
                numpy.float64(0.9999521847135018),
                numpy.float64(4.1602236378036795e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.009970709907418029),
                numpy.float64(6.807079200365669e-19),
                numpy.float64(0.9999502912364905),
                numpy.float64(-1.1820418385973025e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.010162447789895515),
                numpy.float64(-8.587277976588204e-19),
                numpy.float64(0.9999483609941654),
                numpy.float64(-3.511465746349404e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.010354185298728844),
                numpy.float64(-1.0418623725400424e-19),
                numpy.float64(0.9999463939865975),
                numpy.float64(-2.0392268763107976e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.010545922426868378),
                numpy.float64(-2.411104063386565e-19),
                numpy.float64(0.9999443902138591),
                numpy.float64(2.2110076199625822e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.010737659167264492),
                numpy.float64(-8.662615695318155e-19),
                numpy.float64(0.9999423496760239),
                numpy.float64(-8.479953148742818e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.010929395512867571),
                numpy.float64(5.367518754229206e-19),
                numpy.float64(0.999940272373167),
                numpy.float64(-9.120333854516053e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.011121131456628021),
                numpy.float64(1.8305109349461893e-19),
                numpy.float64(0.9999381583053646),
                numpy.float64(1.3332737758794198e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.011312866991496258),
                numpy.float64(3.887446862337419e-19),
                numpy.float64(0.9999360074726946),
                numpy.float64(-3.952492016786769e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.011504602110422715),
                numpy.float64(-5.782191652775988e-19),
                numpy.float64(0.999933819875236),
                numpy.float64(-2.4581425486372508e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.011696336806357838),
                numpy.float64(4.347571255197199e-19),
                numpy.float64(0.9999315955130692),
                numpy.float64(-1.3009494358694794e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.011888071072252093),
                numpy.float64(-4.189518973940274e-19),
                numpy.float64(0.9999293343862761),
                numpy.float64(-9.682068961630918e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012079804901055957),
                numpy.float64(1.517843871695532e-19),
                numpy.float64(0.9999270364949396),
                numpy.float64(4.0761528804220867e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012271538285719925),
                numpy.float64(6.919790764028317e-19),
                numpy.float64(0.9999247018391445),
                numpy.float64(3.793108251266801e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012463271219194511),
                numpy.float64(4.638883111973758e-19),
                numpy.float64(0.9999223304189765),
                numpy.float64(2.0655764370180044e-19),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012655003694430242),
                numpy.float64(-2.9379918448963504e-19),
                numpy.float64(0.9999199222345228),
                numpy.float64(-3.4578811996864666e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012846735704377662),
                numpy.float64(-1.0677317419704059e-19),
                numpy.float64(0.9999174772858718),
                numpy.float64(-9.141730016981581e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.013038467241987333),
                numpy.float64(5.246394490673735e-19),
                numpy.float64(0.9999149955731135),
                numpy.float64(4.222560466074131e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.013230198300209836),
                numpy.float64(-6.153376561797304e-19),
                numpy.float64(0.9999124770963392),
                numpy.float64(-6.3478073380217856e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.013421928871995767),
                numpy.float64(-2.5984933351350486e-19),
                numpy.float64(0.9999099218556415),
                numpy.float64(-3.924821328737653e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01361365895029574),
                numpy.float64(1.9143660996829865e-19),
                numpy.float64(0.9999073298511143),
                numpy.float64(-3.2447420282797203e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01380538852806039),
                numpy.float64(1.3568556842981468e-19),
                numpy.float64(0.9999047010828529),
                numpy.float64(-5.350624947347424e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.013997117598240369),
                numpy.float64(2.6081207045615827e-20),
                numpy.float64(0.9999020355509539),
                numpy.float64(-3.953343506780932e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.014188846153786345),
                numpy.float64(-1.0371362086254954e-19),
                numpy.float64(0.9998993332555154),
                numpy.float64(-1.9233782887023024e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.014380574187649008),
                numpy.float64(-3.8037316687668803e-19),
                numpy.float64(0.9998965941966367),
                numpy.float64(-1.8894712291347778e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.014572301692779066),
                numpy.float64(-8.31725776227412e-19),
                numpy.float64(0.9998938183744185),
                numpy.float64(2.2636296106754623e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.014764028662127246),
                numpy.float64(6.071518942146785e-19),
                numpy.float64(0.999891005788963),
                numpy.float64(-2.7126715363987616e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.014955755088644298),
                numpy.float64(-3.2050091266595937e-19),
                numpy.float64(0.9998881564403733),
                numpy.float64(8.807384156569313e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.015147480965280987),
                numpy.float64(-5.616037941837151e-20),
                numpy.float64(0.9998852703287545),
                numpy.float64(-2.3234705680488246e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.015339206284988102),
                numpy.float64(-8.44625788654017e-19),
                numpy.float64(0.9998823474542126),
                numpy.float64(-3.547781487240854e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.015530931040716449),
                numpy.float64(-6.649927734112778e-20),
                numpy.float64(0.9998793878168549),
                numpy.float64(-3.176911196348676e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.015722655225416857),
                numpy.float64(1.347375420286018e-18),
                numpy.float64(0.9998763914167904),
                numpy.float64(3.4402472093316454e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01591437883204018),
                numpy.float64(9.098143232793742e-19),
                numpy.float64(0.9998733582541293),
                numpy.float64(-5.9311838509919055e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.016106101853537287),
                numpy.float64(-1.6940827414223089e-18),
                numpy.float64(0.999870288328983),
                numpy.float64(-5.554587978146216e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.016297824282859065),
                numpy.float64(8.564146101261611e-19),
                numpy.float64(0.9998671816414644),
                numpy.float64(-3.2739589565602276e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.016489546112956437),
                numpy.float64(-5.092858145965481e-19),
                numpy.float64(0.9998640381916877),
                numpy.float64(5.6062003639559056e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.016681267336780332),
                numpy.float64(2.31098512690526e-19),
                numpy.float64(0.9998608579797685),
                numpy.float64(-9.392291958669977e-20),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.016872987947281714),
                numpy.float64(1.6577009703648142e-19),
                numpy.float64(0.9998576410058239),
                numpy.float64(-2.902309985295473e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01706470793741156),
                numpy.float64(1.5858123281399114e-18),
                numpy.float64(0.9998543872699719),
                numpy.float64(-4.0997508124621864e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01725642730012088),
                numpy.float64(-1.63342605650194e-18),
                numpy.float64(0.9998510967723322),
                numpy.float64(2.3529288546825147e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.017448146028360693),
                numpy.float64(5.129691244134192e-19),
                numpy.float64(0.9998477695130259),
                numpy.float64(2.1417337013710923e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.017639864115082057),
                numpy.float64(-2.758214393724215e-19),
                numpy.float64(0.9998444054921752),
                numpy.float64(5.092505637997117e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01783158155323604),
                numpy.float64(8.778417443834747e-19),
                numpy.float64(0.999841004709904),
                numpy.float64(7.615530286472155e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.018023298335773742),
                numpy.float64(1.4725441179642308e-18),
                numpy.float64(0.9998375671663371),
                numpy.float64(2.844116920136577e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01821501445564629),
                numpy.float64(-1.1741210398871885e-18),
                numpy.float64(0.999834092861601),
                numpy.float64(4.7649903315396874e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01840672990580482),
                numpy.float64(7.419553381283316e-19),
                numpy.float64(0.9998305817958234),
                numpy.float64(1.882514051755112e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01859844467920051),
                numpy.float64(1.4844356446204249e-18),
                numpy.float64(0.9998270339691334),
                numpy.float64(2.5903372213604593e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.018790158768784558),
                numpy.float64(-6.170643476276119e-19),
                numpy.float64(0.9998234493816616),
                numpy.float64(-4.989748039979909e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.018981872167508178),
                numpy.float64(5.61635846526506e-19),
                numpy.float64(0.9998198280335394),
                numpy.float64(2.5028649944818147e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.019173584868322623),
                numpy.float64(-1.6182368312980211e-18),
                numpy.float64(0.9998161699249004),
                numpy.float64(-5.150728884102675e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.019365296864179156),
                numpy.float64(1.4563291545426533e-18),
                numpy.float64(0.9998124750558788),
                numpy.float64(-7.271338997172686e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.019557008148029086),
                numpy.float64(-7.851780073497625e-19),
                numpy.float64(0.9998087434266105),
                numpy.float64(5.1877998082925415e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01974871871282373),
                numpy.float64(3.2628362156532133e-19),
                numpy.float64(0.9998049750372329),
                numpy.float64(-3.635471201616073e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.019940428551514438),
                numpy.float64(1.7334468251694271e-18),
                numpy.float64(0.9998011698878843),
                numpy.float64(-2.380489848661066e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.020132137657052594),
                numpy.float64(-6.797652205048171e-19),
                numpy.float64(0.9997973279787047),
                numpy.float64(-5.182196962548756e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.020323846022389597),
                numpy.float64(-1.420740382027274e-18),
                numpy.float64(0.9997934493098353),
                numpy.float64(2.6265744501269525e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.020515553640476875),
                numpy.float64(9.931913419085461e-19),
                numpy.float64(0.9997895338814188),
                numpy.float64(4.3344087891641635e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.020707260504265895),
                numpy.float64(8.244665862044622e-19),
                numpy.float64(0.9997855816935992),
                numpy.float64(-3.7402954814982855e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02089896660670814),
                numpy.float64(-7.477688653044579e-19),
                numpy.float64(0.9997815927465217),
                numpy.float64(-1.1476248840257783e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02109067194075512),
                numpy.float64(1.1620466560424503e-18),
                numpy.float64(0.9997775670403329),
                numpy.float64(1.1821635763382099e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.021282376499358387),
                numpy.float64(1.5272555545571069e-18),
                numpy.float64(0.999773504575181),
                numpy.float64(5.347024161362458e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.021474080275469508),
                numpy.float64(-4.540796020768857e-19),
                numpy.float64(0.9997694053512153),
                numpy.float64(4.268117703228901e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02166578326204008),
                numpy.float64(-1.1000255111606816e-18),
                numpy.float64(0.9997652693685865),
                numpy.float64(3.893722923779755e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.021857485452021735),
                numpy.float64(1.0754774749655017e-18),
                numpy.float64(0.9997610966274466),
                numpy.float64(9.942217996185247e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.022049186838366135),
                numpy.float64(-1.3171301084507434e-18),
                numpy.float64(0.9997568871279491),
                numpy.float64(5.366000943097804e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02224088741402496),
                numpy.float64(2.2491947884128646e-21),
                numpy.float64(0.9997526408702488),
                numpy.float64(-4.578033463301238e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.022432587171949934),
                numpy.float64(1.4869404295141763e-18),
                numpy.float64(0.9997483578545018),
                numpy.float64(-4.0934129929003316e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.022624286105092806),
                numpy.float64(-1.569017727539126e-18),
                numpy.float64(0.9997440380808654),
                numpy.float64(1.7970728266525288e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02281598420640535),
                numpy.float64(-8.939410779418586e-19),
                numpy.float64(0.9997396815494987),
                numpy.float64(3.522660544415558e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.023007681468839372),
                numpy.float64(7.345144017741901e-19),
                numpy.float64(0.9997352882605617),
                numpy.float64(3.137684269225239e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02319937788534672),
                numpy.float64(1.5683525850811149e-19),
                numpy.float64(0.999730858214216),
                numpy.float64(-1.852668695970532e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02339107344887926),
                numpy.float64(1.0296851750135518e-18),
                numpy.float64(0.9997263914106245),
                numpy.float64(6.961062173096628e-18),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.023582768152388894),
                numpy.float64(2.0725672705782766e-19),
                numpy.float64(0.9997218878499513),
                numpy.float64(2.6431756966230512e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.023774461988827558),
                numpy.float64(-1.5912493488143557e-18),
                numpy.float64(0.9997173475323622),
                numpy.float64(-2.233774791537826e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.023966154951147213),
                numpy.float64(4.775130940234958e-19),
                numpy.float64(0.9997127704580239),
                numpy.float64(3.965310689208705e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.024157847032299864),
                numpy.float64(-1.7070630703102177e-18),
                numpy.float64(0.9997081566271049),
                numpy.float64(-3.3511367028085517e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.024349538225237534),
                numpy.float64(-1.2148277290519903e-18),
                numpy.float64(0.9997035060397746),
                numpy.float64(-2.4490873565944873e-17),
            ],
            shape=(4,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        128,
        4,
    ),
    dtype=numpy.float64,
)
lut_0_1_2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(1.0), numpy.float64(-1.0)], shape=(2,), dtype=numpy.float64
)


def u128_tod(
    r: _utils.Scalar[_utils.uint128], s: _utils.Scalar[numpy.int32]
) -> _utils.Scalar[numpy.float64]:
    r = numpy.array(r, copy=True)
    s = numpy.array(s, copy=True)
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    sh = numpy.array(
        (
            (
                _utils.count_leading_zeros_uint64(
                    numpy.array(
                        _utils.uint128_as_uint64(
                            numpy.array(
                                _utils.uint128_shift_right(
                                    numpy.array(r),
                                    numpy.array(
                                        _utils.uint128_from_high_low(
                                            numpy.array(numpy.uint64(0x00000000000000)),
                                            numpy.array(numpy.uint64(0x00000000000040)),
                                        )
                                    ),
                                )
                            )
                        )
                    )
                )
            ).view(numpy.int32)
        ).astype(numpy.uint64, casting="unsafe")
    )
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    h = numpy.array(
        _utils.uint128_as_uint64(
            numpy.array(
                _utils.uint128_shift_right(
                    numpy.array(r),
                    numpy.array(
                        _utils.uint128_from_uint64(
                            numpy.array((numpy.uint64(75)) - (sh))
                        )
                    ),
                )
            )
        )
    )
    rbit: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    rbit = numpy.array(
        _utils.uint128_as_int32(
            numpy.array(
                _utils.uint128_bitwise_and(
                    numpy.array(
                        _utils.uint128_shift_right(
                            numpy.array(r),
                            numpy.array(
                                _utils.uint128_from_uint64(
                                    numpy.array((numpy.uint64(74)) - (sh))
                                )
                            ),
                        )
                    ),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000001)),
                        )
                    ),
                )
            )
        )
    )
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array((lut)[(s).astype(numpy.uintp, casting="unsafe")])
    v = numpy.array(
        (((v).view(numpy.uint64)) - ((sh) << (numpy.uint64(52)))).view(numpy.float64)
    )
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a = numpy.array(((h).astype(numpy.float64, casting="unsafe")) * (v))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    b = numpy.array(((lut_0)[(rbit).astype(numpy.uintp, casting="unsafe")]) * (v))
    return numpy.array((a) + (b))


def mhUU(
    a: _utils.Scalar[_utils.uint128], b: _utils.Scalar[_utils.uint128]
) -> _utils.Scalar[_utils.uint128]:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    ah: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ah = numpy.array(
        _utils.uint128_as_uint64(
            numpy.array(
                _utils.uint128_shift_right(
                    numpy.array(a),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000040)),
                        )
                    ),
                )
            )
        )
    )
    al: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    al = numpy.array(_utils.uint128_as_uint64(numpy.array(a)))
    bh: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    bh = numpy.array(
        _utils.uint128_as_uint64(
            numpy.array(
                _utils.uint128_shift_right(
                    numpy.array(b),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000040)),
                        )
                    ),
                )
            )
        )
    )
    bl: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    bl = numpy.array(_utils.uint128_as_uint64(numpy.array(b)))
    ahbh: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    ahbh = numpy.array(
        _utils.uint128_multiply(
            numpy.array(_utils.uint128_from_uint64(numpy.array(ah))),
            numpy.array(_utils.uint128_from_uint64(numpy.array(bh))),
        )
    )
    ahbl: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    ahbl = numpy.array(
        _utils.uint128_multiply(
            numpy.array(_utils.uint128_from_uint64(numpy.array(ah))),
            numpy.array(_utils.uint128_from_uint64(numpy.array(bl))),
        )
    )
    albh: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    albh = numpy.array(
        _utils.uint128_multiply(
            numpy.array(_utils.uint128_from_uint64(numpy.array(al))),
            numpy.array(_utils.uint128_from_uint64(numpy.array(bh))),
        )
    )
    ahbh = numpy.array(
        _utils.uint128_add(
            numpy.array(ahbh),
            numpy.array(
                _utils.uint128_add(
                    numpy.array(
                        _utils.uint128_shift_right(
                            numpy.array(ahbl),
                            numpy.array(
                                _utils.uint128_from_high_low(
                                    numpy.array(numpy.uint64(0x00000000000000)),
                                    numpy.array(numpy.uint64(0x00000000000040)),
                                )
                            ),
                        )
                    ),
                    numpy.array(
                        _utils.uint128_shift_right(
                            numpy.array(albh),
                            numpy.array(
                                _utils.uint128_from_high_low(
                                    numpy.array(numpy.uint64(0x00000000000000)),
                                    numpy.array(numpy.uint64(0x00000000000040)),
                                )
                            ),
                        )
                    ),
                )
            ),
        )
    )
    return numpy.array(ahbh)


def evalPS(
    u: _utils.Scalar[_utils.uint128],
    u2: _utils.Scalar[_utils.uint128],
    u2h: _utils.Scalar[_utils.uint128],
    u4: _utils.Scalar[_utils.uint128],
) -> _utils.Scalar[_utils.uint128]:
    u = numpy.array(u, copy=True)
    u2 = numpy.array(u2, copy=True)
    u2h = numpy.array(u2h, copy=True)
    u4 = numpy.array(u4, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    sh = numpy.array(
        _utils.uint128_subtract(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0xA335E33BAD570E)),
                    numpy.array(numpy.uint64(0x44C54995BB97635)),
                )
            ),
            numpy.array(
                _utils.uint128_multiply(
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x0265A5999D06C4)),
                        )
                    ),
                    numpy.array(u2h),
                )
            ),
        )
    )
    sh = numpy.array(mhUU(sh, u4))
    s = numpy.array(
        mhUU(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x14ABBCE625BE52BE)),
                    numpy.array(numpy.uint64(0xABB8E5506CA45B03)),
                )
            ),
            u2,
        )
    )
    s = numpy.array(
        _utils.uint128_subtract(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0xC90FDAA22168C234)),
                    numpy.array(numpy.uint64(0xC4C6628B80DBED80)),
                )
            ),
            numpy.array(s),
        )
    )
    s = numpy.array(_utils.uint128_add(numpy.array(s), numpy.array(sh)))
    return numpy.array(mhUU(s, u))


def evalPC(
    u2: _utils.Scalar[_utils.uint128],
    u2h: _utils.Scalar[_utils.uint128],
    u4: _utils.Scalar[_utils.uint128],
) -> _utils.Scalar[_utils.uint128]:
    u2 = numpy.array(u2, copy=True)
    u2h = numpy.array(u2h, copy=True)
    u4 = numpy.array(u4, copy=True)
    sh: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    sh = numpy.array(
        _utils.uint128_subtract(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x155D3C7E3CBEF9)),
                    numpy.array(numpy.uint64(0xEEC6962368FB7C41)),
                )
            ),
            numpy.array(
                _utils.uint128_multiply(
                    numpy.array(u2h),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x003C3E845B5510)),
                        )
                    ),
                )
            ),
        )
    )
    sh = numpy.array(
        _utils.uint128_subtract(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x40F07C206D6B0EC)),
                    numpy.array(numpy.uint64(0xD4C9076E3DB78FED)),
                )
            ),
            numpy.array(mhUU(sh, u2)),
        )
    )
    s: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    s = numpy.array(
        mhUU(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x4EF4F326F9177969)),
                    numpy.array(numpy.uint64(0x2B71366CBCF0B096)),
                )
            ),
            u2,
        )
    )
    s = numpy.array(
        _utils.uint128_subtract(
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
                    numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
                )
            ),
            numpy.array(s),
        )
    )
    return numpy.array(_utils.uint128_add(numpy.array(s), numpy.array(mhUU(sh, u4))))


def reduce_large(
    r: _utils.Scalar[numpy.float64], x: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.uint64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (
            (((t).view(numpy.uint64)) >> (numpy.uint64(52))) & (numpy.uint64(2047))
        ).astype(numpy.int32, casting="unsafe")
    )
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m = numpy.array(
        (numpy.uint64(4503599627370496))
        | (((t).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(((e) - (numpy.int32(1011))) // (numpy.int32(64)))
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    f = numpy.array(((e) - (numpy.int32(1011))) & (numpy.int32(63)))
    V0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    V1: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    if (f) == (numpy.int32(0)):
        V0 = numpy.array((_T)[(i).astype(numpy.uintp, casting="unsafe")])
        V1 = numpy.array(
            (_T)[((i) + (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")]
        )
    else:
        V0 = numpy.array(
            (
                ((_T)[(i).astype(numpy.uintp, casting="unsafe")])
                << ((f).astype(numpy.uint64, casting="unsafe"))
            )
            | (
                ((_T)[((i) + (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")])
                >> (((numpy.int32(64)) - (f)).astype(numpy.uint64, casting="unsafe"))
            )
        )
        V1 = numpy.array(
            (
                ((_T)[((i) + (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")])
                << ((f).astype(numpy.uint64, casting="unsafe"))
            )
            | (
                ((_T)[((i) + (numpy.int32(2))).astype(numpy.uintp, casting="unsafe")])
                >> (((numpy.int32(64)) - (f)).astype(numpy.uint64, casting="unsafe"))
            )
        )

    u: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    u = numpy.array(
        _utils.uint128_bitwise_or(
            numpy.array(_utils.uint128_from_uint64(numpy.array(V1))),
            numpy.array(
                _utils.uint128_shift_left(
                    numpy.array(_utils.uint128_from_uint64(numpy.array(V0))),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000040)),
                        )
                    ),
                )
            ),
        )
    )
    u = numpy.array(
        _utils.uint128_multiply(
            numpy.array(_utils.uint128_from_uint64(numpy.array(m))), numpy.array(u)
        )
    )
    u = numpy.array(
        _utils.uint128_add(
            numpy.array(u),
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x01000000000000)),
                    numpy.array(numpy.uint64(0x810000000000000)),
                )
            ),
        )
    )
    t = numpy.array(
        (
            _utils.uint128_as_uint64(
                numpy.array(
                    _utils.uint128_shift_right(
                        numpy.array(
                            _utils.uint128_shift_left(
                                numpy.array(u),
                                numpy.array(
                                    _utils.uint128_from_high_low(
                                        numpy.array(numpy.uint64(0x00000000000000)),
                                        numpy.array(numpy.uint64(0x0000000000000F)),
                                    )
                                ),
                            )
                        ),
                        numpy.array(
                            _utils.uint128_from_high_low(
                                numpy.array(numpy.uint64(0x00000000000000)),
                                numpy.array(numpy.uint64(0x0000000000004B)),
                            )
                        ),
                    )
                )
            )
        ).astype(numpy.float64, casting="unsafe")
    )
    r[()] = ((t) * (numpy.float64(3.3881317890172014e-21))) - (
        numpy.float64(1.52587890625e-5)
    )
    return numpy.array(
        _utils.uint128_as_uint64(
            numpy.array(
                _utils.uint128_shift_right(
                    numpy.array(u),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000071)),
                        )
                    ),
                )
            )
        )
    )


def fasttwosum(
    x: _utils.Scalar[numpy.float64],
    y: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x) + (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((s) - (x))
    e[()] = (y) - (z)
    return numpy.array(s)


def fastsum(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    yh: _utils.Scalar[numpy.float64],
    yl: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    yh = numpy.array(yh, copy=True)
    yl = numpy.array(yl, copy=True)
    sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(fasttwosum(xh, yh, sl))
    e[()] = ((xl) + (yl)) + (sl)
    return numpy.array(sh)


def muldd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((xh) * (ch))
    l[()] = (((xh) * (cl)) + ((xl) * (ch))) + (
        _utils.mul_add_float64(numpy.array(xh), numpy.array(ch), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


def reduce_large_acc(
    r: _utils.Scalar[_utils.uint128],
    neg: _utils.Scalar[numpy.int32],
    x: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.uint64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (
            (((t).view(numpy.uint64)) >> (numpy.uint64(52))) & (numpy.uint64(2047))
        ).astype(numpy.int32, casting="unsafe")
    )
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m = numpy.array(
        (numpy.uint64(4503599627370496))
        | (((t).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (numpy.int32(-1)) + (((e) - (numpy.int32(947))) // (numpy.int32(64)))
    )
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    f = numpy.array(((e) - (numpy.int32(1011))) & (numpy.int32(63)))
    V0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    V0 = numpy.array(
        ((_T)[(i).astype(numpy.uintp, casting="unsafe")])
        if ((i) >= (numpy.int32(0)))
        else (numpy.uint64(0))
    )
    V1: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    V1 = numpy.array(
        (_T)[((i) + (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")]
    )
    V2: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    V2 = numpy.array(
        (_T)[((i) + (numpy.int32(2))).astype(numpy.uintp, casting="unsafe")]
    )
    if (f) != (numpy.int32(0)):
        V0 = numpy.array(
            ((V0) << ((f).astype(numpy.uint64, casting="unsafe")))
            | (
                (V1)
                >> (((numpy.int32(64)) - (f)).astype(numpy.uint64, casting="unsafe"))
            )
        )
        V1 = numpy.array(
            ((V1) << ((f).astype(numpy.uint64, casting="unsafe")))
            | (
                (V2)
                >> (((numpy.int32(64)) - (f)).astype(numpy.uint64, casting="unsafe"))
            )
        )
        V2 = numpy.array(
            ((V2) << ((f).astype(numpy.uint64, casting="unsafe")))
            | (
                ((_T)[((i) + (numpy.int32(3))).astype(numpy.uintp, casting="unsafe")])
                >> (((numpy.int32(64)) - (f)).astype(numpy.uint64, casting="unsafe"))
            )
        )

    u: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    u = numpy.array(
        _utils.uint128_bitwise_or(
            numpy.array(_utils.uint128_from_uint64(numpy.array(V1))),
            numpy.array(
                _utils.uint128_shift_left(
                    numpy.array(_utils.uint128_from_uint64(numpy.array(V0))),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000040)),
                        )
                    ),
                )
            ),
        )
    )
    u = numpy.array(
        _utils.uint128_multiply(
            numpy.array(_utils.uint128_from_uint64(numpy.array(m))), numpy.array(u)
        )
    )
    v: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    v = numpy.array(
        _utils.uint128_multiply(
            numpy.array(_utils.uint128_from_uint64(numpy.array(m))),
            numpy.array(_utils.uint128_from_uint64(numpy.array(V2))),
        )
    )
    u = numpy.array(
        _utils.uint128_add(
            numpy.array(u),
            numpy.array(
                _utils.uint128_shift_right(
                    numpy.array(v),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000040)),
                        )
                    ),
                )
            ),
        )
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    k = numpy.array(
        _utils.uint128_as_uint64(
            numpy.array(
                _utils.uint128_shift_right(
                    numpy.array(u),
                    numpy.array(
                        _utils.uint128_from_high_low(
                            numpy.array(numpy.uint64(0x00000000000000)),
                            numpy.array(numpy.uint64(0x00000000000073)),
                        )
                    ),
                )
            )
        )
    )
    u = numpy.array(
        _utils.uint128_bitwise_and(
            numpy.array(u),
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x07FFFFFFFFFFFF)),
                    numpy.array(numpy.uint64(0xFFFFFFFFFFFFFFFF)),
                )
            ),
        )
    )
    neg[()] = _utils.uint128_as_int32(
        numpy.array(
            _utils.uint128_shift_right(
                numpy.array(u),
                numpy.array(
                    _utils.uint128_from_high_low(
                        numpy.array(numpy.uint64(0x00000000000000)),
                        numpy.array(numpy.uint64(0x00000000000072)),
                    )
                ),
            )
        )
    )
    if (neg) != (numpy.int32(0)):
        k = numpy.array(((k) + (numpy.uint64(1))) & (numpy.uint64(8191)))
        u = numpy.array(
            _utils.uint128_subtract(
                numpy.array(
                    _utils.uint128_from_high_low(
                        numpy.array(numpy.uint64(0x08000000000000)),
                        numpy.array(numpy.uint64(0x00000000000000)),
                    )
                ),
                numpy.array(u),
            )
        )

    r[()] = u
    return numpy.array(k)


def sin_large_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    r: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    neg: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    k = numpy.array(reduce_large_acc(r, neg, x))
    r = numpy.array(
        _utils.uint128_shift_left(
            numpy.array(r),
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x00000000000000)),
                    numpy.array(numpy.uint64(0x00000000000003)),
                )
            ),
        )
    )
    u2: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    u2 = numpy.array(mhUU(r, r))
    u4: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    u4 = numpy.array(mhUU(u2, u2))
    u2h: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    u2h = numpy.array(
        _utils.uint128_shift_right(
            numpy.array(u2),
            numpy.array(
                _utils.uint128_from_high_low(
                    numpy.array(numpy.uint64(0x00000000000000)),
                    numpy.array(numpy.uint64(0x00000000000040)),
                )
            ),
        )
    )
    sbit: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    sbit = numpy.array(
        (numpy.int32(0)) if ((x) > (numpy.float64(0.0))) else (numpy.int32(1))
    )
    sbit = numpy.array(
        (
            ((sbit).astype(numpy.uint64, casting="unsafe"))
            ^ ((k) >> (numpy.uint64(12)))
        ).astype(numpy.int32, casting="unsafe")
    )
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i1 = numpy.array(
        (((k) >> (numpy.uint64(6))) & (numpy.uint64(63))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    i2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i2 = numpy.array(((k) & (numpy.uint64(63))).astype(numpy.int32, casting="unsafe"))
    s1u: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    c1u: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    s1: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    s1 = numpy.array(
        ((S1u)[(i1).astype(numpy.uintp, casting="unsafe")])
        if ((i1) <= (numpy.int32(32)))
        else ((S1u)[((numpy.int32(64)) - (i1)).astype(numpy.uintp, casting="unsafe")])
    )
    c1: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    c1 = numpy.array(
        ((S1u)[((numpy.int32(32)) - (i1)).astype(numpy.uintp, casting="unsafe")])
        if ((i1) <= (numpy.int32(32)))
        else ((S1u)[((i1) - (numpy.int32(32))).astype(numpy.uintp, casting="unsafe")])
    )
    s1u = numpy.array(
        mhUU(s1, numpy.array((C2u)[(i2).astype(numpy.uintp, casting="unsafe")]))
    )
    t = numpy.array(
        mhUU(c1, numpy.array((S2u)[(i2).astype(numpy.uintp, casting="unsafe")]))
    )
    s1u = numpy.array(
        (_utils.uint128_add(numpy.array(s1u), numpy.array(t)))
        if ((i1) < (numpy.int32(32)))
        else (_utils.uint128_subtract(numpy.array(s1u), numpy.array(t)))
    )
    c1u = numpy.array(
        mhUU(c1, numpy.array((C2u)[(i2).astype(numpy.uintp, casting="unsafe")]))
    )
    t = numpy.array(
        mhUU(s1, numpy.array((S2u)[(i2).astype(numpy.uintp, casting="unsafe")]))
    )
    c1u = numpy.array(
        (_utils.uint128_subtract(numpy.array(c1u), numpy.array(t)))
        if ((i1) < (numpy.int32(32)))
        else (_utils.uint128_add(numpy.array(c1u), numpy.array(t)))
    )
    Sr: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    Sr = numpy.array(evalPS(r, u2, u2h, u4))
    Cr: numpy.ndarray[tuple[()], numpy.dtype[_utils.uint128]] = numpy.zeros(
        (), dtype=_utils.uint128
    )
    Cr = numpy.array(evalPC(u2, u2h, u4))
    s1u = numpy.array(mhUU(s1u, Cr))
    c1u = numpy.array(mhUU(c1u, Sr))
    if ((((i1) < (numpy.int32(32))).astype(numpy.int32, casting="safe")) ^ (neg)) != (
        numpy.int32(0)
    ):
        s1u = numpy.array(_utils.uint128_add(numpy.array(s1u), numpy.array(c1u)))
    else:
        if _utils.uint128_less(numpy.array(s1u), numpy.array(c1u)):
            s1u = numpy.array(
                _utils.uint128_subtract(numpy.array(c1u), numpy.array(s1u))
            )
            sbit = numpy.array((sbit) ^ (numpy.int32(1)))
        else:
            s1u = numpy.array(
                _utils.uint128_subtract(numpy.array(s1u), numpy.array(c1u))
            )

    return numpy.array(u128_tod(s1u, sbit))


def sin_small_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2h = numpy.array((x) * (x))
    x2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2l = numpy.array(
        _utils.mul_add_float64(numpy.array(x), numpy.array(x), numpy.array(-(x2h)))
    )
    h = numpy.array((numpy.float64(0.00833333333327091)) * (x2h))
    h = numpy.array((h) + (numpy.float64(-9.251854266180608e-18)))
    h = numpy.array(fasttwosum(numpy.array(numpy.float64(-0.16666666666666666)), h, l))
    h = numpy.array(muldd(h, l, x2h, x2l, l))
    h = numpy.array(muldd(h, l, x, numpy.array(numpy.float64(0.0)), l))
    h = numpy.array(fasttwosum(x, h, t))
    l = numpy.array((l) + (t))
    return numpy.array((h) + (l))


def cr_sin_moderate(
    x: _utils.Scalar[numpy.float64], sbit: _utils.Scalar[numpy.int32]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    sbit = numpy.array(sbit, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint((numpy.float64(5215.189175235227)) * (ax)))
    rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rh = numpy.array(
        _utils.mul_add_float64(
            numpy.array(k),
            numpy.array(numpy.float64(-0.00019174759848570515)),
            numpy.array(ax),
        )
    )
    rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rl = numpy.array((k) * (numpy.float64(-7.474650873702107e-21)))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((rh) + (rl))
    r2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r2 = numpy.array((r) * (r))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j = numpy.array((k).astype(numpy.int64, casting="unsafe"))
    sbit = numpy.array(
        (sbit)
        ^ (
            (((j) >> (numpy.int64(14))) & (numpy.int64(1))).astype(
                numpy.int32, casting="unsafe"
            )
        )
    )
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i1 = numpy.array(
        (((j) >> (numpy.int64(7))) & (numpy.int64(127))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    i2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i2 = numpy.array(((j) & (numpy.int64(127))).astype(numpy.int32, casting="unsafe"))
    s1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s1h = numpy.array(
        muldd(
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
            ),
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)]
            ),
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(3)]
            ),
            s1l,
        )
    )
    s2h = numpy.array(
        muldd(
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
            ),
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)]
            ),
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(3)]
            ),
            s2l,
        )
    )
    Sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sh = numpy.array(fastsum(s1h, s1l, s2h, s2l, Sl))
    Ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Ch = numpy.array(
        (
            (((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
            * (((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
        )
        - (
            (((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
            * (((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(
        (r) * ((numpy.float64(1.0)) - ((numpy.float64(0.16666666659950335)) * (r2)))
    )
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        (r2) * ((numpy.float64(-0.5)) + ((numpy.float64(0.041666666655141404)) * (r2)))
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array(Sh)
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(((Sl) + ((Sh) * (ch))) + ((Ch) * (sh)))
    fh = numpy.array(((lut_0_1_2)[(sbit).astype(numpy.uintp, casting="unsafe")]) * (fh))
    fl = numpy.array(((lut_0_1_2)[(sbit).astype(numpy.uintp, casting="unsafe")]) * (fl))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    lb = numpy.array((fh) + ((fl) - (numpy.float64(1.0122043719688889e-19))))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ub = numpy.array((fh) + ((fl) + (numpy.float64(1.0122043719688889e-19))))
    if (ub) == (lb):
        return numpy.array(lb)

    if (numpy.abs(x)) < (numpy.float64(1.52587890625e-5)):
        return numpy.array(sin_small_accurate(x))

    return numpy.array(sin_large_accurate(x))


def cr_sin_large(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    j = numpy.array(reduce_large(r, ax))
    sbit: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    sbit = numpy.array(
        (numpy.int32(0)) if ((x) > (numpy.float64(0.0))) else (numpy.int32(1))
    )
    r2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r2 = numpy.array((r) * (r))
    sbit = numpy.array(
        (
            ((sbit).astype(numpy.uint64, casting="unsafe"))
            ^ ((j) >> (numpy.uint64(14)))
        ).astype(numpy.int32, casting="unsafe")
    )
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i1 = numpy.array(
        (((j) >> (numpy.uint64(7))) & (numpy.uint64(127))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    i2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i2 = numpy.array(((j) & (numpy.uint64(127))).astype(numpy.int32, casting="unsafe"))
    s1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s1h = numpy.array(
        muldd(
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
            ),
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)]
            ),
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(3)]
            ),
            s1l,
        )
    )
    s2h = numpy.array(
        muldd(
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(
                ((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
            ),
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)]
            ),
            numpy.array(
                ((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(3)]
            ),
            s2l,
        )
    )
    Sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sh = numpy.array(fastsum(s1h, s1l, s2h, s2l, Sl))
    Ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Ch = numpy.array(
        (
            (((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
            * (((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
        )
        - (
            (((U1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
            * (((U2)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(
        (r)
        * (
            (numpy.float64(6.283185307179586))
            - ((numpy.float64(41.341700961418276)) * (r2))
        )
    )
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        (r2)
        * (
            (numpy.float64(-19.739208802178716))
            + ((numpy.float64(64.93938786554104)) * (r2))
        )
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array(Sh)
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(((Sl) + ((Sh) * (ch))) + ((Ch) * (sh)))
    fh = numpy.array(((lut_0_1_2)[(sbit).astype(numpy.uintp, casting="unsafe")]) * (fh))
    fl = numpy.array(((lut_0_1_2)[(sbit).astype(numpy.uintp, casting="unsafe")]) * (fl))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    lb = numpy.array((fh) + ((fl) - (numpy.float64(1.088437337221776e-19))))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ub = numpy.array((fh) + ((fl) + (numpy.float64(1.088437337221776e-19))))
    if (lb) == (ub):
        return numpy.array(lb)

    return numpy.array(sin_large_accurate(x))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def sin(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded sine function for binary64 value."""
    return sin_vectorised(x)  # type: ignore[return-value]


def sin_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (
            (((t).view(numpy.uint64)) >> (numpy.uint64(52))) & (numpy.uint64(2047))
        ).astype(numpy.int32, casting="unsafe")
    )
    if (e) < (numpy.int32(997)):
        au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        au = numpy.array(((t).view(numpy.uint64)) << (numpy.uint64(1)))
        if (au) == (numpy.uint64(0)):
            return numpy.array(x)

        res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        res = numpy.array(
            _utils.mul_add_float64(
                numpy.array(x),
                numpy.array(numpy.float64(-5.551115123125783e-17)),
                numpy.array(x),
            )
        )
        return numpy.array(res)

    if (e) < (numpy.int32(1054)):
        return numpy.array(
            cr_sin_moderate(
                x,
                numpy.array(
                    (((t).view(numpy.uint64)) >> (numpy.uint64(63))).astype(
                        numpy.int32, casting="unsafe"
                    )
                ),
            )
        )

    if (e) == (numpy.int32(2047)):
        t = numpy.array(numpy.uint64(9221120237041090560).view(numpy.float64))
        return numpy.array(numpy.uint64(9221120237041090560).view(numpy.float64))

    return numpy.array(cr_sin_large(x))


sin_vectorised = numpy.vectorize(
    sin_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
