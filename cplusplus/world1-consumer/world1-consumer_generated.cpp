#include "world1_consumer_cpp.h"

#include <expected>
#include <iostream>
#include <tuple>
#include <utility>

::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&&
exports::mydefined::package3hl16smu1p::itf1_fileconsumer::Transfer(
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& f) {
  return std::move(f);
}

std::tuple<::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&&,
           ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&&>
exports::mydefined::package3hl16smu1p::itf1_fileconsumer::TransferTwo(
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& a,
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& b) {
  return {std::move(a), std::move(b)};
}

std::tuple<::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::Group&&,
           ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&&>
exports::mydefined::package3hl16smu1p::itf1_fileconsumer::GroupRoundtrip(
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::Group&& g,
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& seed) {
  return {std::move(g), std::move(seed)};
}

::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&&
exports::mydefined::package3hl16smu1p::itf1_fileconsumer::CascadeOwn(
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& a,
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& /*b*/,
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& /*c*/,
    ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit::File&& /*d*/) {
  return std::move(a);
}

std::expected<void, wit::Void> exports::wasi::cli::run::Run() {
  using namespace ::mydefined::package3hl16smu1p::itf0_tmmdqdfhit;

  std::cout << "[min-group] run begin" << std::endl;
  auto a = OpenTemp();  // size=1
  auto b = OpenTemp();  // size=2
  auto g = MakeGroup(std::move(a), std::move(b));

  std::cout << "[min-group] before sizes" << std::endl;
  auto [sa, sb] = g.Sizes();
  std::cout << "[min-group] after sizes (" << sa << ", " << sb << ")" << std::endl;

  if (sa != 1 || sb != 2) {
    std::cout << "[min-group] FAIL expected (1,2)" << std::endl;
    return std::unexpected(wit::Void{});
  }

  std::cout << "[min-group] PASS" << std::endl;
  return {};
}
